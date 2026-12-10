import sys, os, io, json, hashlib
import numpy as np
from PIL import Image
import UnityPy
S=sys.argv[1]; D=sys.argv[2]
env=UnityPy.load(D)
fmt_map={10:'DXT1',12:'DXT5',3:'RGB24'}
names=['MainUI2','TitleBG','TitleBG_LOAD','EpilepsyWarning','OptionsUI','OptionsUI_2','OptionsUI_3','LoadScreen_1_Small','SaveToggle_Load','SaveToggle_Save']
man=[]
for o in env.objects:
    if o.type.name!='Texture2D': continue
    d=o.read()
    if d.m_Name not in names: continue
    fmt=int(d.m_TextureFormat); sd=d.m_StreamData
    img=Image.open(f'{S}/newtex/{d.m_Name}.png').convert('RGBA').transpose(Image.FLIP_TOP_BOTTOM)  # Unity guarda de baixo pra cima
    if fmt==3:
        data=img.convert('RGB').tobytes()
    else:
        b=io.BytesIO(); img.save(b,'DDS',pixel_format=fmt_map[fmt]); data=b.getvalue()[128:]
    assert len(data)==sd.size, (d.m_Name,len(data),sd.size)
    path=os.path.join(D,sd.path)
    with open(path,'rb') as f: f.seek(sd.offset); orig=f.read(sd.size)
    open(f'{S}/patch/{d.m_Name}.bin','wb').write(data)
    man.append(dict(name=d.m_Name,file=sd.path,offset=sd.offset,size=sd.size,orig_sha256=hashlib.sha256(orig).hexdigest(),new_sha256=hashlib.sha256(data).hexdigest()))
json.dump(man,open(f'{S}/patch/manifest.json','w'),indent=1)
for m in man: print(m['name'],m['file'],m['offset'],m['size'])
