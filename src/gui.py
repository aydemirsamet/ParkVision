"""ParkVision masaüstü inceleme ekranı."""
import os
from pathlib import Path

import cv2
from PySide6.QtCore import Qt, QLocale, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import (
    QApplication, QButtonGroup, QComboBox, QDoubleSpinBox, QFileDialog, QFrame,
    QHBoxLayout, QLabel, QMainWindow, QMessageBox, QProgressBar, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget,
)

from .occupancy import Analyzer, METHODS
from . import vision

STYLE = """
QWidget { color:#172f44; font-size:14px; }
QWidget#root { background:#eef3f5; }
QFrame#header { background:#122d40; }
QFrame#card { background:white; border-radius:14px; }
QLabel#brand { color:white; font-weight:700; font-size:23px; }
QLabel#badge { background:#4cdebe; color:#122d40; font-weight:800; font-size:21px; border-radius:9px; }
QLabel#heading { font-weight:700; font-size:19px; }
QLabel#muted { color:#506a7f; font-size:13px; }
QLabel#preview { background:#e5ebee; border-radius:8px; }
QPushButton, QComboBox, QDoubleSpinBox { padding:7px 10px; border:1px solid #cedbe2; background:white; border-radius:7px; }
QPushButton { font-weight:600; }
QPushButton:hover { background:#e4f5f3; border-color:#008677; }
QPushButton:checked { background:#d5f5ef; color:#006457; border-color:#75c6b8; }
QPushButton#primary { background:#4cdebe; color:#103141; border:none; padding:10px 16px; }
QPushButton#primary:hover { background:#81f0d5; }
QPushButton#save { color:white; background:#244559; border-color:#537186; padding:9px 16px; }
QPushButton#save:hover { background:#325d71; }
QPushButton:disabled { color:#9eacb2; }
QComboBox QAbstractItemView { background:white; selection-background-color:#d5f5ef; selection-color:#122d40; }
QProgressBar { border:none; border-radius:4px; background:#e9eef1; }
QLabel#summary { font-size:18px; font-weight:700; background:#e6f6f3; color:#076559; padding:12px; border-radius:8px; }
"""


def label(text, style=""):
    widget = QLabel(text)
    widget.setObjectName(style)
    widget.setTextFormat(Qt.PlainText)
    return widget


def button(text, action, style=""):
    widget = QPushButton(text)
    widget.setObjectName(style)
    widget.setCursor(Qt.PointingHandCursor)
    widget.clicked.connect(action)
    return widget


def row(layout):
    line = QHBoxLayout()
    line.setSpacing(8)
    layout.addLayout(line)
    return line


def card(parent, stretch=0):
    frame = QFrame()
    frame.setObjectName("card")
    parent.addWidget(frame, stretch)
    box = QVBoxLayout(frame)
    box.setContentsMargins(18, 18, 18, 18)
    box.setSpacing(12)
    return box


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ParkVision · Otopark doluluk analizi")
        self.resize(1170, 790)
        self.analyzer = Analyzer()
        self.frame = None
        self.pixmap = None
        root = QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)
        root.setStyleSheet(STYLE)
        layout = QVBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        header = QFrame()
        header.setObjectName("header")
        layout.addWidget(header)
        top = QHBoxLayout(header)
        top.setContentsMargins(24, 15, 24, 15)
        badge = label("P", "badge")
        badge.setAlignment(Qt.AlignCenter)
        badge.setFixedSize(36, 36)
        top.addWidget(badge)
        top.addWidget(label("ParkVision", "brand"))
        top.addStretch()
        top.addWidget(button("Sonucu kaydet", self.save, "save"))
        top.addWidget(button("Fotoğraf aç", self.open_file, "primary"))

        body = row(layout)
        body.setContentsMargins(20, 18, 20, 18)
        body.setSpacing(16)
        left = card(body, 1)
        nav = row(left)
        self.filename = label("", "heading")
        self.filename.setMinimumWidth(95)
        self.filename.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        nav.addWidget(self.filename, 1)
        self.views = QButtonGroup(self)
        for i, text in enumerate(("Orijinal", "Hizalanmış", "Maske", "Sonuç")):
            item = button(text, self.refresh)
            item.setCheckable(True)
            self.views.addButton(item, i)
            nav.addWidget(item)
        self.views.button(3).setChecked(True)
        self.preview = label("", "preview")
        self.preview.setAlignment(Qt.AlignCenter)
        self.preview.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
        self.preview.setMinimumSize(360, 240)
        left.addWidget(self.preview, 1)
        samples = row(left)
        samples.addWidget(label("Veri seti", "muted"))
        self.files = QComboBox()
        self.files.addItem("Harici fotoğraf", None)
        self.files.model().item(0).setEnabled(False)
        for path in sorted(self.analyzer.raw.glob("*.JPG")):
            self.files.addItem(path.name, path)
        self.files.activated.connect(self.select)
        self.prev = button("Önceki", lambda: self.select(self.files.currentIndex()-1))
        self.next = button("Sonraki", lambda: self.select(self.files.currentIndex()+1))
        samples.addWidget(self.prev)
        samples.addWidget(self.files, 1)
        samples.addWidget(self.next)
        samples.addWidget(button("Çizgi ihlali", lambda: self.load(self.analyzer.raw / "DSC_9435.JPG")))

        right = card(body)
        right.parentWidget().setFixedWidth(315)
        right.addWidget(label("Doluluk analizi", "heading"))
        self.summary = label("", "summary")
        self.summary.setAlignment(Qt.AlignCenter)
        right.addWidget(self.summary)
        right.addWidget(label("Yöntem", "muted"))
        self.method = QComboBox()
        for key, title in METHODS.items():
            self.method.addItem(title, key)
        self.method.setCurrentIndex(self.method.findData(self.analyzer.selected))
        right.addWidget(self.method)
        line = row(right)
        line.addWidget(label("Eşik", "muted"))
        self.threshold = QDoubleSpinBox()
        self.threshold.setLocale(QLocale("tr_TR"))
        self.threshold.setDecimals(1)
        self.threshold.setRange(0, 100)
        self.threshold.setSingleStep(0.5)
        self.threshold.setPrefix("%")
        line.addWidget(self.threshold, 1)
        line.addWidget(button("Sıfırla", self.reset_threshold))
        self.method.currentIndexChanged.connect(self.reset_threshold)
        self.threshold.valueChanged.connect(self.refresh)
        self.reset_threshold()
        right.addSpacing(6)
        right.addWidget(label("Park alanları", "heading"))
        self.slots = {}
        for key in vision.SLOTS:
            line = row(right)
            line.addWidget(label(key))
            bar = QProgressBar()
            bar.setTextVisible(False)
            bar.setRange(0, 1000)
            bar.setFixedHeight(8)
            line.addWidget(bar, 1)
            score, status = label(""), label("")
            score.setFixedWidth(66)
            score.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            status.setFixedWidth(54)
            status.setAlignment(Qt.AlignCenter)
            line.addWidget(score)
            line.addWidget(status)
            self.slots[key] = (bar, score, status)
        self.agreement = label("")
        self.agreement.setWordWrap(True)
        right.addWidget(self.agreement)
        right.addStretch()
        note = label("Yüzde, alandaki işaretli piksel oranıdır. Eşiğe ulaşan alan dolu sayılır.", "muted")
        note.setWordWrap(True)
        right.addWidget(note)
        self.load(self.analyzer.raw / "DSC_9405.JPG")

    def reset_threshold(self):
        self.threshold.setValue(100*self.analyzer.thresholds[self.method.currentData()])
        self.refresh()

    def select(self, index):
        if 0 < index < self.files.count():
            self.load(self.files.itemData(index))

    def load(self, path):
        try:
            frame = self.analyzer.analyze(path)
        except (ValueError, OSError, cv2.error) as exc:
            if self.frame is None:
                raise
            self.files.setCurrentIndex(self.index)
            QMessageBox.warning(self, "Fotoğraf açılamadı", str(exc))
            return
        self.frame = frame
        self.index = (self.files.findText(frame.path.name)
                      if frame.path.parent == self.analyzer.raw else 0)
        self.index = max(0, self.index)
        self.files.setCurrentIndex(self.index)
        self.prev.setEnabled(self.index > 1)
        self.next.setEnabled(self.index < self.files.count()-1)
        self.filename.setText(frame.path.name)
        self.filename.setToolTip(str(frame.path))
        self.refresh()

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Fotoğraf seç", str(self.analyzer.raw), "Fotoğraf (*.jpg *.JPG *.jpeg *.png *.PNG)")
        if path:
            self.load(path)

    def save(self):
        default = self.frame.path.stem + "_" + self.method.currentData() + ".png"
        path, _ = QFileDialog.getSaveFileName(self, "İşaretli sonucu kaydet", default, "PNG (*.png)")
        if path:
            path = Path(path)
            if path.suffix.lower() != ".png":
                path = Path(str(path) + ".png")
            if path.resolve() == self.frame.path:
                QMessageBox.warning(self, "Kayıt", "Kaynak dosyadan farklı bir ad seçin.")
            elif not self.result_image.save(str(path), "PNG"):
                QMessageBox.warning(self, "Kayıt", "Dosya yazılamadı.")

    def refresh(self):
        if self.frame is None:
            return
        method = self.method.currentData()
        decisions, annotated = self.frame.result(method, self.threshold.value()/100)
        thresholds = {**self.analyzer.thresholds, method: self.threshold.value()/100}
        differing = self.frame.disagreements(thresholds)
        message = ("Farklı karar: " + ", ".join(differing) if differing
                   else "Üç yöntem de aynı kararı verdi.")
        self.agreement.setText(message)
        color, bg = ("#98411b", "#fff2de") if differing else ("#3d586c", "#edf3f6")
        self.agreement.setStyleSheet(
            f"font-size:13px;color:{color};background:{bg};padding:8px;border-radius:6px;")
        count = sum(decisions.values())
        self.summary.setText(f"{6-count} boş     /     {count} dolu")
        for key, (bar, score, status) in self.slots.items():
            value = self.frame.scores[key][method]
            full = decisions[key]
            color, bg = ("#ae3d21", "#ffede7") if full else ("#007569", "#e1f5ef")
            status.setText("Dolu" if full else "Boş")
            status.setStyleSheet(f"font-weight:600;color:{color};background:{bg};padding:4px;border-radius:6px;")
            score.setText(f"%{value*100:.1f}".replace(".", ","))
            bar.setValue(round(value*1000))
            bar.setStyleSheet("QProgressBar::chunk {background:"+color+";border-radius:4px;}")
        self.result_image = self.qimage(annotated)
        mask = self.frame.masks["edges" if method == "edge" else method]
        source = (self.frame.original, self.frame.warp, mask, annotated[-vision.H:])[self.views.checkedId()]
        self.pixmap = QPixmap.fromImage(self.qimage(source))
        self.fit()

    @staticmethod
    def qimage(array):
        fmt = QImage.Format_Grayscale8 if array.ndim == 2 else QImage.Format_BGR888
        return QImage(array.data, array.shape[1], array.shape[0], array.strides[0], fmt).copy()

    def fit(self):
        if self.pixmap is not None:
            self.preview.setPixmap(self.pixmap.scaled(
                self.preview.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        QTimer.singleShot(0, self.fit)


def run():
    # Bazı Linux OpenCV paketleri kendi Qt 5 eklentilerini ayarlıyor.
    if "cv2/qt/plugins" in os.environ.get("QT_QPA_PLATFORM_PLUGIN_PATH", ""):
        os.environ.pop("QT_QPA_PLATFORM_PLUGIN_PATH")
    app = QApplication([])
    try:
        window = Window()
    except (ValueError, OSError, cv2.error) as exc:
        QMessageBox.critical(None, "ParkVision başlatılamadı", str(exc))
        return
    window.show()
    app.exec()
