import json,os,sys,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:
  try:return json.load(e)
  except Exception:return {}
 except Exception:return {}
def rf(s):
 r=s//4;return r,2*(s%4)+r%2
def nm(s):
 r,f=rf(s);return "abcdefgh"[f]+str(r+1)
D=[[] for _ in range(32)];J=[[] for _ in range(32)]
for s in range(32):
 r,f=rf(s)
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   t=a*4+(b-a%2)//2;D[s].append((t,dr))
   c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:J[s].append((t,c*4+(d-c%2)//2,dr))
def jp(b,s,p,sd,q):
 o=[]
 for m,t,dr in J[s]:
  if b[m]*sd<0 and not b[t] and (abs(p)==2 or dr==sd):
   c=b[:];c[s]=0;c[m]=0;c[t]=p;w=q+[t]
   if abs(p)==1 and t//4==(7 if sd>0 else 0):o.append(tuple(w))
   else:
    r=jp(c,t,p,sd,w);o.extend(r or [tuple(w)])
 return o
def gen(b,sd):
 c=[]
 for s,p in enumerate(b):
  if p*sd>0:c+= [(s,w) for w in jp(b,s,p,sd,[])]
 if c:return c
 m=[]
 for s,p in enumerate(b):
  if p*sd>0:
   for t,dr in D[s]:
    if not b[t] and (abs(p)==2 or dr==sd):m.append((s,(t,)))
 return m
def ap(b,m):
 s,q=m;c=b[:];p=c[s];c[s]=0;u=s
 for t in q:
  r1,f1=rf(u);r2,f2=rf(t)
  if abs(r2-r1)==2:c[(r1+r2)//2*4+((f1+f2)//2-((r1+r2)//2%2))//2]=0
  u=t
 if abs(p)==1 and t//4==(7 if p>0 else 0):p*=2
 c[t]=p;return c
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:
   r,f=rf(i)
   if p==1:s+=100+6*r+(4 if r==0 else 0)+(2 if 2<f<5 else 0)
   elif p==-1:s-=100+6*(7-r)+(4 if r==7 else 0)+(2 if 2<f<5 else 0)
   elif p==2:s+=170+(2 if 2<f<5 else 0)
   else:s-=170+(2 if 2<f<5 else 0)
 return s
TT={};ND=[0];LIM=45000;KL=[0]*40
class Out(Exception):pass
def cap(m):return abs(m[1][0]//4-m[0]//4)==2
def qs(b,sd,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise Out
 v=sd*ev(b)
 if v>=be or pl>24:return be if v>=be else v
 if v>a:a=v
 for m in gen(b,sd):
  if not cap(m):continue
  v=-qs(ap(b,m),-sd,-be,-a,pl+1)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,sd,d,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise Out
 if d<=0:return qs(b,sd,a,be,pl)
 ms=gen(b,sd)
 if not ms:return -9999+pl
 k=(tuple(b),sd,d);e=TT.get(k)
 if e:
  sc,fl,mv=e
  if fl==0:return sc
  if fl==1:a=max(a,sc)
  elif fl==2:be=min(be,sc)
  if a>=be:return sc
  if mv in ms:ms.remove(mv);ms.insert(0,mv)
 ms.sort(key=lambda m:(not cap(m),m!=KL[pl],-len(m[1])))
 bs=-10**9;bm=ms[0];ao=a
 for m in ms:
  v=-sr(ap(b,m),-sd,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not cap(m):KL[pl]=m
   break
 fl=1 if bs>=be else 2 if bs<=ao else 0
 TT[k]=(bs,fl,bm)
 return bs
def choose(b,sd,ex):
 ms=[m for m in gen(b,sd) if mv(m) not in ex]
 if not ms:return None
 if len(ms)==1:return mv(ms[0])
 if len(TT)>150000:TT.clear()
 ND[0]=0;bm=ms[0];d=1
 try:
  while d<=10:
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   bs=-10**9;a=-10**9;bb=bm
   for m in ms:
    v=-sr(ap(b,m),-sd,d-1,-10**9,-a,1)
    if v>bs:bs=v;bb=m
    if v>a:a=v
   bm=bb;d+=1
 except Out:pass
 return mv(bm)
def mv(m):return nm(m[0])+"".join(nm(t) for t in m[1])
def bd(s):
 return [{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in s.split()[0]]
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 if g.get("status")!="your_move":
  if not g:sys.exit(1)
  continue
 ex=set()
 while g.get("status")=="your_move":
  pos=g["position"];b=bd(pos);sd=1 if pos.split()[1]=="b" else -1
  m=choose(b,sd,ex)
  if m is None:sys.exit(1)
  h=post("/move",{"game":g["game"],"move":m})
  if h.get("status") in("your_move","over"):g=h
  else:
   ex.add(m)
   g=post("/game",{})
   if g.get("status")=="done":break
 print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
