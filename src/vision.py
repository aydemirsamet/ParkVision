"""Klasik görüntü işleme: sayfa hizalama, fark, kenar ve morfoloji."""
import cv2
import numpy as np

from .edge_detection import canny, new_edges as subtract_edges
from .morphology import combine, morphology

W,H=840,594
SLOTS={}
for i in range(6):
    # P1–P3 sağda, P4–P6 solda; PARKVISION başlığı sağa bakar.
    row=i%3
    y0=(40.5+72*row)/297
    y1=(40.5+72*(row+1))/297
    x0,x1=(262/420,382/420) if i<3 else (22/420,142/420)
    SLOTS[f"P{i+1}"]=(round(x0*W),round(y0*H),round(x1*W),round(y1*H))

def read_image(path):
    """Windows'ta Türkçe yol adları da desteklenir."""
    data=np.fromfile(str(path),dtype=np.uint8)
    return decode_image(data, path)


def decode_image(data, path):
    if not data.size:
        raise ValueError(f"Dosya boş: {path}")
    image=cv2.imdecode(data,cv2.IMREAD_COLOR)
    if image is None: raise ValueError(f"Görüntü okunamadı: {path}")
    return image

def write_image(path,image):
    from pathlib import Path
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    ok,data=cv2.imencode(path.suffix,image)
    if not ok: raise ValueError(f"Çıktı yazılamadı: {path}")
    data.tofile(str(path))

def order_corners(q):
    q=np.asarray(q,dtype=np.float32).reshape(4,2)
    s=q.sum(1);d=q[:,0]-q[:,1]
    return np.array([q[s.argmin()],q[d.argmax()],q[s.argmax()],q[d.argmin()]],np.float32)

def find_page(im):
    """Kağıdın nötr renk bölgesini Lab ile ayır, konturdan dört köşe çıkar."""
    h,w=im.shape[:2]
    if min(h, w) < 32 or max(h, w) > 8 * min(h, w):
        raise ValueError("Fotoğrafın boyutları maket analizi için uygun değil.")
    work=cv2.resize(im,(1000,round(1000*h/w)),interpolation=cv2.INTER_AREA)
    lab=cv2.cvtColor(work,cv2.COLOR_BGR2LAB);hh,ww=lab.shape[:2]
    b,a=lab[:,:,2],lab[:,:,1]
    middle=b[int(.3*hh):int(.7*hh),int(.46*ww):int(.54*ww)]
    med=float(np.median(middle))
    mask=((b<=med+3)&(a>=119)&(a<=137)).astype(np.uint8)*255
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8))
    mask=cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if not contours: raise ValueError("Kâğıt bulunamadı. Dört köşenin de göründüğü bir fotoğraf seçin.")
    hull=cv2.convexHull(max(contours,key=cv2.contourArea))
    if cv2.contourArea(hull)<.08*hh*ww: raise ValueError("Kağıt alanı çok küçük.")
    for eps in (.012,.018,.025,.035,.045,.06):
        q=cv2.approxPolyDP(hull,eps*cv2.arcLength(hull,True),True)
        if len(q)==4:break
    if len(q)!=4:q=cv2.boxPoints(cv2.minAreaRect(hull))
    return order_corners(q)/np.array([ww,hh],np.float32)

def detect_orientation(warp):
    """Dikey PARKVISION yazısının bulunduğu kenarı seç."""
    gray = cv2.cvtColor(warp, cv2.COLOR_BGR2GRAY)

    def title_score(image):
        # Harfler boyunca parlaklık sık değişir. En belirgin 10 sütunu al.
        strip = image[240:354, 750:830]
        gradient = cv2.Sobel(strip, cv2.CV_32F, 0, 1)
        return np.sort(np.abs(gradient).sum(axis=0))[-10:].sum()

    left = title_score(gray[::-1, ::-1])
    right = title_score(gray)
    return "left" if left > right else "right"

def rectify(im,corners=None,orientation="auto"):
    """Normalize edilmiş 4 köşeden homografi; yön elle veya otomatik."""
    if orientation not in ("left", "right", "auto"):
        raise ValueError("Yön left, right veya auto olmalı.")
    q=find_page(im) if corners is None else np.asarray(corners,np.float32)
    if (q.shape != (4, 2) or not np.isfinite(q).all()
            or not cv2.isContourConvex(q) or cv2.contourArea(q, oriented=True) < .025
            or (corners is not None and ((q < 0).any() or (q > 1).any()))):
        raise ValueError("Geçersiz dört köşe.")
    h,w=im.shape[:2]
    matrix=cv2.getPerspectiveTransform(q*np.array([w,h],np.float32),np.float32([[0,0],[W-1,0],[W-1,H-1],[0,H-1]]))
    warp=cv2.warpPerspective(im,matrix,(W,H),borderMode=cv2.BORDER_REPLICATE)
    if cv2.cvtColor(warp, cv2.COLOR_BGR2GRAY).std() < 3:
        raise ValueError("Kontrast çok düşük. Park çizgilerinin göründüğü bir fotoğraf seçin.")
    direction=detect_orientation(warp) if orientation=="auto" else orientation
    if direction=="left":warp=cv2.rotate(warp,cv2.ROTATE_180)
    return warp,q,direction

def prepare(warp):
    lab=cv2.cvtColor(cv2.GaussianBlur(warp,(5,5),0),cv2.COLOR_BGR2LAB).astype(np.float32)
    g=lab[:,:,0]
    # Koridordan zeminin medyan aydınlığını ölç; araç bölgelerine bağlı değildir.
    aisle=g[int(.15*H):int(.85*H),int(.43*W):int(.57*W)]
    center=float(np.median(aisle))
    # Aydınlık değişimine karşı zemine göre oranlı normalize et.
    gray=np.clip(g*150/max(center,35),0,255).astype(np.uint8)
    chroma=lab[:,:,1:]-np.median(lab[int(.2*H):int(.8*H),int(.43*W):int(.57*W),1:].reshape(-1,2),axis=0)
    edges=canny(gray)
    return gray,chroma,edges,center

def features(warp,ref):
    """Aynı park alanlarında üç klasik ölçüm: fark, kenar, birleşik."""
    g,c,e,light=prepare(warp)
    rg,rc,re,_=prepare(ref)
    # Geniş ölçekli baskı/gürültü değişimini bastır, renk farkını da koru.
    delta=cv2.absdiff(cv2.GaussianBlur(g,(7,7),0),cv2.GaussianBlur(rg,(7,7),0))
    chroma=np.linalg.norm(c-rc,axis=2)
    diff=morphology((delta>35).astype(np.uint8)*255)
    # Renksel sapma, gölgenin oluşturduğu yalnızca parlaklık farkından bağımsız kanıt.
    color=morphology((chroma>19).astype(np.uint8)*255)
    new_edges = subtract_edges(e, re)
    fused = combine(color, diff, new_edges, (delta > 58) & (g > rg))
    scores={}
    for key,(x0,y0,x1,y1) in SLOTS.items():
        # çizgi, stoper ve P etiketi sınırlarını dışarıda bırak.
        if key in ("P1","P2","P3"): x1-=round(.050*W)
        else: x0+=round(.050*W)
        x0+=5;x1-=5;y0+=7;y1-=7
        roi=np.s_[y0:y1,x0:x1]
        scores[key]={"difference":float(np.mean(diff[roi]>0)),
                     "edge":float(np.mean(new_edges[roi]>0)),
                     "hybrid":float(np.mean(fused[roi]>0))}
    return scores,{"gray":g,"delta":delta,"edges":new_edges,"difference":diff,"color":color,"hybrid":fused},light

def predict(scores,method,threshold):
    # Önceki betiklerin vision.predict çağrısını koru.
    from .occupancy import predict as classify
    return classify(scores, method, threshold)

def annotate(warp,labels):
    result=warp.copy()
    for key,(x0,y0,x1,y1) in SLOTS.items():
        color=(35,45,220) if labels[key] else (40,190,40)
        overlay=result.copy();cv2.rectangle(overlay,(x0,y0),(x1,y1),color,-1)
        result=cv2.addWeighted(overlay,.17,result,.83,0)
        cv2.rectangle(result,(x0,y0),(x1,y1),color,3)
        text=f'{key} {"DOLU" if labels[key] else "BOS"}'
        cv2.putText(result,text,(x0+8,y0+22),cv2.FONT_HERSHEY_SIMPLEX,.57,(0,0,0),3,cv2.LINE_AA)
        cv2.putText(result,text,(x0+8,y0+22),cv2.FONT_HERSHEY_SIMPLEX,.57,(255,255,255),1,cv2.LINE_AA)
    bar=np.full((55,W,3),30,np.uint8)
    cv2.putText(bar,f'PARKVISION    BOS: {6-sum(labels.values())} / 6    DOLU: {sum(labels.values())} / 6',(16,36),0,.8,(255,255,255),2)
    return np.vstack([bar,result])
