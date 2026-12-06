import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 for d in range(4):
  a=r+(1 if d<2 else -1);b=f+(-1 if d%2==0 else 1)
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+b//2
  a+=1 if d<2 else -1;b+=-1 if d%2==0 else 1
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+b//2
C=(-2,0,1,2,2,1,0,-2)
M=[6*(i//4)+C[(i%4)*2+(i//4)%2] for i in range(32)]
K=[24-2*abs(2*((i%4)*2+(i//4)%2)-7)-2*abs(2*(i//4)-7) for i in range(32)]
T={};H={};N=[0];B=20000
class X(Exception):pass
def D(p):return(0,3)if abs(p)==2 else((0,1)if p>0 else(2,3))
def jp(b,i,p,pa,cp,o):
 a,z=D(p);f=0
 for d in range(a,z+1):
  l=J[i*4+d]
  if l<0 or b[l]:continue
  m=S[i*4+d];v=b[m]
  if not v or v*p>0:continue
  f=1;b[m]=0;pa.append(l);cp.append(m)
  if abs(p)==1 and(l>=28 if p>0 else l<4):o.append((tuple(pa),tuple(cp)))
  else:jp(b,l,p,pa,cp,o)
  cp.pop();pa.pop();b[m]=v
 if not f and cp:o.append((tuple(pa),tuple(cp)))
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   b[i]=0;jp(b,i,p,[i],[],o);b[i]=p
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   a,z=D(p)
   for d in range(a,z+1):
    t=S[i*4+d]
    if t>=0 and not b[t]:o.append(((i,t),()))
 return o
def AP(b,m):
 f=m[0][0];t=m[0][-1];p=b[f];v=[]
 for c in m[1]:v.append(b[c]);b[c]=0
 b[f]=0;cr=abs(p)==1 and(t>=28 if p>0 else t<4);b[t]=p*2 if cr else p
 return(p,v,cr)
def UN(b,m,u):
 p,v,cr=u;b[m[0][-1]]=0;b[m[0][0]]=p
 for c,x in zip(m[1],v):b[c]=x
def E(b,s,q):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+M[i]
  elif p==2:v+=300+K[i]
  elif p==-1:v-=100+M[31-i]
  elif p==-2:v-=300+K[31-i]
 if q>24:v=v*(40-q)//16
 return v*s+4
def A(b,s,d,a,be,q,y):
 N[0]+=1
 if N[0]>B:raise X
 if q>=40:return 0
 k=(tuple(b),s);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 mv=G(b,s)
 if not mv:return y-100000
 if d<=0:
  mv=[m for m in mv if m[1]]
  if not mv:return E(b,s,q)
 ao=a;best=-1000000;bm=None
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 mv.sort(key=lambda m:(-len(m[1]),-H.get((m[0][0],m[0][-1]),0)))
 for m in mv:
  u=AP(b,m)
  try:v=-A(b,-s,d-1,-be,-a,0 if m[1] else q+1,y+1)
  except X:UN(b,m,u);raise
  UN(b,m,u)
  if v>best:best=v;bm=m
  if best>a:a=best
  if a>=be:
   if not m[1]:
    t=(m[0][0],m[0][-1]);H[t]=H.get(t,0)+d*d
   break
 if len(T)>200000:T.clear()
 T[k]=(d,1 if best>=be else(2 if best<=ao else 0),best,bm)
 return best
def Rt(b,s,q):
 mv=G(b,s)
 if len(mv)==1:return mv[0]
 be=-1000000;bm=mv[0]
 for m in mv:
  u=AP(b,m);v=-E(b,-s,0 if m[1] else q+1);UN(b,m,u)
  if v>be:be=v;bm=m
 if len(T)>100000:T.clear()
 N[0]=0
 for d in range(1,12):
  a=-1000000;cb=None
  try:
   for m in mv:
    u=AP(b,m);v=-A(b,-s,d-1,-1000000,-a,0 if m[1] else q+1,1);UN(b,m,u)
    if v>a:a=v;cb=m
  except X:break
  if cb:bm=cb;mv.remove(cb);mv.insert(0,cb)
 return bm
def post(p,bo):
 r=R.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(r)as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
def txt(m):
 o=""
 for q in m:
  r=q//4;f=(q%4)*2+r%2;o+="abcdefgh"[f]+str(r+1)
 return o
def choose(po):
 f=po.split();s=1 if f[1]=="b" else -1;q=int(f[2])
 b=[(0,1,2,0,0,-1,-2)[".bB..wW".find(c)]for c in f[0]]
 return txt(Rt(b,s,q)[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
