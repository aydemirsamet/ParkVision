import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from src.gui import QApplication, QFileDialog, QMessageBox, Window


class InterfaceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_controls_and_export(self):
        win = Window()
        self.addCleanup(win.close)
        win.show()
        self.app.processEvents()
        self.assertEqual(win.slots["P2"][2].text(), "Dolu")
        self.assertEqual(win.slots["P6"][2].text(), "Dolu")
        win.next.click()
        self.assertEqual(win.frame.path.name, "DSC_9406.JPG")
        win.prev.click()
        self.assertEqual(win.frame.path.name, "DSC_9405.JPG")
        win.load(win.analyzer.raw / "DSC_9435.JPG")
        self.assertIn("P2", win.agreement.text())
        self.assertEqual(win.slots["P2"][2].text(), "Boş")
        win.method.setCurrentIndex(win.method.findData("edge"))
        self.assertEqual(win.slots["P2"][2].text(), "Dolu")
        win.threshold.setValue(100)
        self.assertIn("6 boş", win.summary.text())
        win.reset_threshold()
        self.assertEqual(win.threshold.value(), 2)
        for view in win.views.buttons():
            view.click()
            self.assertFalse(win.preview.pixmap().isNull())
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ölçüm.png"
            with patch.object(QFileDialog, "getSaveFileName", return_value=(str(path), "PNG")):
                win.save()
            self.assertTrue(path.read_bytes().startswith(b"\x89PNG"))
            with patch.object(QMessageBox, "warning") as warning:
                win.load(Path(directory) / "missing.jpg")
                warning.assert_called_once()
            self.assertEqual(win.frame.path.name, "DSC_9435.JPG")
