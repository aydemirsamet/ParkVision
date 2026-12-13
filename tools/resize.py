"""Orijinal JPG'leri tekrar çalışma boyutuna getirir."""
from pathlib import Path
import argparse, cv2
import numpy as np
p=argparse.ArgumentParser()
p.add_argument("source",type=Path)
p.add_argument("destination",type=Path)
a=p.parse_args()
a.destination.mkdir(parents=True,exist_ok=True)
for path in sorted(a.source.glob("DSC_*.JPG")):
    im=cv2.imdecode(np.fromfile(str(path),dtype=np.uint8),cv2.IMREAD_COLOR)
    if im is None: raise ValueError(path)
    h,w=im.shape[:2]
    s=min(1,1500/max(h,w))
    if s<1: im=cv2.resize(im,(round(w*s),round(h*s)),interpolation=cv2.INTER_AREA)
    cv2.imencode(".jpg",im,[cv2.IMWRITE_JPEG_QUALITY,92])[1].tofile(str(a.destination/path.name))
