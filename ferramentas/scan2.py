import sys, struct, os, re
D=sys.argv[1]
seen=set()
for fn in ['level0','level1','level2','level3','level4','level5','level6','level7','level8','level9','level10','level11','level12','level13','level14','level15','level16']:
    b=open(os.path.join(D,fn),'rb').read(); i=0; n=len(b); out=[]
    while i<n-4:
        L=struct.unpack_from('<i',b,i)[0]
        if 2<=L<60 and i+4+L<=n:
            try:
                t=b[i+4:i+4+L].decode('ascii')
                if re.fullmatch(r"[A-Z][A-Za-z'!?.,\- ]*",t) and ' ' not in t.strip() or (fn=='level0' and re.fullmatch(r"[A-Za-z0-9'!?.,:\-()/ %]+",t)):
                    if t not in seen: seen.add(t); out.append(t)
                    i+=4+L; continue
            except UnicodeDecodeError: pass
        i+=1
    print(fn, out)
