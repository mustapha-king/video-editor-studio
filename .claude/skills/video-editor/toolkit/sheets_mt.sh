source ~/.claude/skills/editor-v1/scripts/env.sh
M=~/editor-v1/mt; O=/mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out
D=/mnt/c/Users/EMPEROR/Downloads
"$EV1_PY" - <<'PY'
import cv2, numpy as np, os, glob, subprocess
M=os.path.expanduser('~/editor-v1/mt'); O='/mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out'
rows=[]
for f in sorted(glob.glob(M+'/clips/c*.mp4')):
    cid=os.path.basename(f)[:-4]
    cap=cv2.VideoCapture(f); n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); fps=cap.get(cv2.CAP_PROP_FPS)
    tiles=[]
    for k in range(6):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(n*(k+0.5)/6)); ok,im=cap.read()
        if not ok: im=np.zeros((1920,1080,3),np.uint8)
        tiles.append(cv2.resize(im,(108,192)))
    lab=np.zeros((192,70,3),np.uint8); cv2.putText(lab,cid,(4,100),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,255),2)
    cv2.putText(lab,f'{n/fps:.0f}s',(4,130),cv2.FONT_HERSHEY_SIMPLEX,0.55,(200,200,200),1)
    rows.append(np.hstack([lab]+tiles))
for k in range(0,len(rows),10):
    cv2.imwrite(f'{O}/clips_{k//10}.jpg', np.vstack(rows[k:k+10]))
# photos
ph=sorted(glob.glob('/mnt/c/Users/EMPEROR/Downloads/Bro No 1 photos/*.jpg'))
tiles=[]
for f in ph:
    im=cv2.imread(f)
    if im is None: im=np.zeros((200,150,3),np.uint8)
    im=cv2.resize(im,(150,200)); cv2.putText(im,os.path.basename(f)[-7:-4],(4,24),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,255),2); tiles.append(im)
while len(tiles)%8: tiles.append(np.zeros((200,150,3),np.uint8))
g=[np.hstack(tiles[k:k+8]) for k in range(0,len(tiles),8)]
for j in range(0,len(g),5):
    cv2.imwrite(f'{O}/photos_{j//5}.jpg', np.vstack(g[j:j+5]))
print(len(ph),'photos',len(rows),'clips')
PY
