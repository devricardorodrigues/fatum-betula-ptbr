import UnityPy, sys, os
D, out = sys.argv[1], sys.argv[2]
env = UnityPy.load(D)
n=0
for obj in env.objects:
    if obj.type.name in ('Texture2D',):
        try:
            d = obj.read(); im = d.image
            name = d.m_Name.replace('/','_')
            im.save(os.path.join(out, f"{name}__{d.m_Width}x{d.m_Height}.png")); n+=1
        except Exception as e: pass
print(n)
