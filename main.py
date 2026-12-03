import json,os,re
W=lambda s:re.findall(r'\w+',s)
K='5h3s5t7a5a7e6l5b'
V='yay hug nap safe vent hype alone game'.split()
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
d=json.load(open(I+'/'+f));m=d['message'];u=d['mood'];w={x.lower()for x in W(m)};n=[]
for h in d['history']:
 if h[0]=='u':
  t=W(h[6:])
  if w&{x.lower()for x in t if len(x)>2}:n+=[x for x in t if x[0].isupper()and x not in n]
open(O+'/'+f[:-2]+'out','w').write(json.dumps({'reply':d['name']+', '+' '.join(n+[V[K.index(str(len(u))+u[0])//2],u]),'remember':[x for x in W(m)if x[0].isupper()]}))
