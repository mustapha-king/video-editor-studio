source ~/.claude/skills/editor-v1/scripts/env.sh >/dev/null 2>&1
mkdir -p ~/editor-v1/mt/ext /mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/ps
$EV1_PY - <<'PY'
import os,glob
from PIL import Image, ImageDraw
try:
    import pillow_heif
except Exception: pass
src='/mnt/c/Users/EMPEROR/Downloads/Bro No 1 videos/_extras (duplicates and photos)'
out=os.path.expanduser('~/editor-v1/mt/ext')
files=sorted(f for f in glob.glob(src+'/*') if f.lower().endswith(('.jpg','.jfif','.jpeg','.png')))
items=[]
for k,f in enumerate(files):
    try:
        im=Image.open(f).convert('RGB')
    except Exception as e:
        continue
    im.thumbnail((1500,1500)); n=f'x{k+1:03d}'
    im.save(f'{out}/{n}.jpg',quality=88); items.append((n,im))
print(len(items),'extras saved')
def sheet(lst,name,cols=8,cell=210):
    rows=(len(lst)+cols-1)//cols
    S=Image.new('RGB',(cols*cell,rows*cell),(20,20,20))
    d=ImageDraw.Draw(S)
    for i,(n,im) in enumerate(lst):
        t=im.copy(); t.thumbnail((cell-6,cell-6)); S.paste(t,((i%cols)*cell+3,(i//cols)*cell+3))
        d.rectangle([(i%cols)*cell+3,(i//cols)*cell+3,(i%cols)*cell+55,(i//cols)*cell+19],fill=(0,0,0)); d.text(((i%cols)*cell+6,(i//cols)*cell+5),n,fill=(255,255,0))
    S.save('/mnt/c/Users/EMPEROR/AppData/Local/Temp/ev1_out/ps/'+name,quality=85)
P=[]
for f in sorted(glob.glob(os.path.expanduser('~/editor-v1/videos/mt0/assets/img/p*.jpg'))):
    P.append((os.path.basename(f)[:-4],Image.open(f).convert('RGB')))
sheet(P,'photos_p.jpg')
for j in range(0,len(items),64): sheet(items[j:j+64],f'photos_x{j//64}.jpg')
PY
