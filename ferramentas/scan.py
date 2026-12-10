import sys, struct, os, re, json
D=sys.argv[1]; out=sys.argv[2]
res=[]
for fn in sorted(os.listdir(D)):
    p=os.path.join(D,fn)
    if not os.path.isfile(p) or fn.endswith(('.resS','.resource','.info','.config')): continue
    b=open(p,'rb').read()
    i=0; n=len(b)
    while i<n-4:
        L=struct.unpack_from('<i',b,i)[0]
        if 4<=L<4000 and i+4+L<=n:
            s=b[i+4:i+4+L]
            try:
                t=s.decode('utf-8')
                if all(c.isprintable() or c in '\r\n\t' for c in t) and re.search(r'[A-Za-z]{2,}\W+[A-Za-z]{2,}',t) and ' ' in t:
                    res.append((fn,i,t)); i+=4+L; continue
            except UnicodeDecodeError: pass
        i+=1
json.dump(res,open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(res))
