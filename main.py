import json as j,os,re
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
W=re.compile(r'\w+').findall
f=os.listdir(i)[0]
d=j.load(open(i+'/'+f))
V=W(d['message'])
m={w.lower() for w in V if w[2:]}
r=[]
for h in d['history']:
 if h[0]=='u' and any(w.lower() in m for w in W(h[6:])):r+=[w for w in W(h[6:]) if w[0].isupper()]
n=[w for w in V if w[0].isupper()]
q=d['mood']
g='alone vent game hype yay x x safe nap hug'.split()[(ord(q[0])+2*ord(q[1])+8*ord(q[2]))%10]
p=f"{d['name']} {g} i am here "+' '.join(r)
open(o+'/'+f[:-3]+'.out','w').write(j.dumps({'reply':p,'remember':n}))
