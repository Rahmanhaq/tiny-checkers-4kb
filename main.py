import json as j,os
from urllib.request import*
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=Request(U+p,j.dumps(b).encode(),{"content-type":"application/json"})
 try:
  with urlopen(q)as x:return j.load(x)
 except Exception:raise SystemExit(p)
S=[];J=[];MP=[];KP=[];DR=(1,1,-1,-1);DF=(-1,1,-1,1);CR=(0xF0000000,15)
def Q(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else-1
for q in range(32):
 r=q//4;f=(q&3)*2+(r&1)
 for a,b in zip(DR,DF):S.append(Q(r+a,f+b));J.append(Q(r+2*a,f+2*b))
 MP.append((0,0,2,4,7,11,16,0)[r]+3*(2<=r<=5 and 2<=f<=5)-(f%7==0)+(0,0,8,0,4,0,8,0)[f]*(r==0));KP.append(3*(min(f,7-f)+min(r,7-r))-6)
def ev(b,w,k):
 m=p=n=0
 for x,v in((b,1),(w,-1)):
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;n+=1
   if k&l:m+=130*v;p+=KP[q]*v
   else:m+=100*v;p+=MP[q if v>0 else 31-q]*v
 return m+p+int(m*(24-n)/96)
def jp(st,q,kg,f0,f1,oc,th,tk,o,s):
 a=0
 for d in range(f0,f1+1):
  l=J[q*4+d]
  if l<0 or oc>>l&1:continue
  mi=S[q*4+d];m2=1<<mi
  if th&m2:
   a=1;t2=tk|m2
   if not kg and CR[s]>>l&1:o.append((st|(l<<5)|1024,t2))
   else:jp(st,l,kg,f0,f1,oc&~m2,th&~m2,t2,o,s)
 if not a and tk:o.append((st|(q<<5),tk))
def gn(b,w,k,s):
 us=(b,w)[s];th=(w,b)[s];oc=us|th;o=[];x=us;P=[]
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;P.append((q,k&l))
 for q,kg in P:
  f0=0 if kg else(0 if s==0 else 2)
  jp(q,q,kg,f0,3 if kg else f0+1,oc&~(1<<q),th,0,o,s)
 if o:return list(dict.fromkeys(o))
 for q,kg in P:
  f0=0 if kg else(0 if s==0 else 2)
  for d in range(f0,4 if kg else f0+2):
   t=S[q*4+d]
   if t>=0 and oc>>t&1==0:
    cr=(not kg and CR[s]>>t&1)<<10
    o.append((q|(t<<5)|cr,0))
 return o
def mk(b,w,k,s,mv,ca):
 f=mv&31;t=(mv>>5)&31;cr=mv>>10&1
 u=(b,w)[s];v=(w,b)[s]
 nu=(u&~(1<<f))|(1<<t);nv=v&~ca;nk=k&~ca
 if k>>f&1:nk=nk^(1<<f)|(1<<t)
 elif cr:nk|=1<<t
 return(nu,nv,nk)if s==0 else(nv,nu,nk)
T={};N=[0];KL=[0]*128;HY=[0]*2048
class X(Exception):pass
CAP=20000
def OK(z,tm,tc,k,y,s):
 mv,ca=z
 if mv==tm and ca==tc:return 1<<28
 if ca:return(1<<26)+ca.bit_count()*5+(ca&k).bit_count()*2
 if mv>>10&1:return 1<<25
 if mv==KL[y]:return 1<<24
 return HY[s*1024+(mv&1023)]
def sc(b,w,k,s,d,a,e,y,q):
 N[0]+=1
 if N[0]>CAP:raise X
 if q>=40:return 0
 ms=gn(b,w,k,s)
 if not ms:return-99999+y
 if d<=0 and not ms[0][1]:
  v=ev(b,w,k);return v if s==0 else-v
 if d<0:d=0
 kk=(b,w,k,s,q);z=T.get(kk);tm=tc=-1
 if z and z[0]>=d:
  tm=z[3];tc=z[4]
  if z[2]==0:return z[1]
  if z[2]==1:a=max(a,z[1])
  elif z[2]==2:e=min(e,z[1])
  if a>=e:return z[1]
 ms.sort(key=lambda z:OK(z,tm,tc,k,y,s),reverse=True)
 B=-1000000;f=2;bm=ms[0][0];bc=ms[0][1]
 for mv,ca in ms:
  nb,nw,nk=mk(b,w,k,s,mv,ca)
  r=-sc(nb,nw,nk,1-s,d-1,-e,-a,y+1,0 if ca else q+1)
  if r>B:B=r;bm=mv;bc=ca
  if B>a:a=B
  if a>=e:
   f=1
   if not ca and mv>>10&1==0:KL[y]=mv;HY[s*1024+(mv&1023)]+=d*d
   break
 else:f=0
 if abs(B)<90000:T[kk]=(d,B,f,bm,bc)
 return B
def nm(t):
 r=int(t[1])-1;return r*4+(ord(t[0])-97-(r&1))//2
def md(a,b):return next(S[a*4+d]for d in range(4)if J[a*4+d]==b)
def ps(p):
 f=p.split();b=w=k=0
 for i,c in enumerate(f[0]):
  v='.bBwW'.index(c)
  if v:
   t=1<<i
   if v>2:w|=t
   else:b|=t
   if v%2==0:k|=t
 return b,w,k,0 if f[1]=='b' else 1,int(f[2])
def ch(p,lg):
 b,w,k,s,q=ps(p)
 if len(lg)==1:return lg[0]
 ms=[]
 for x in lg:
  sq=[nm(x[i:i+2])for i in range(0,len(x),2)]
  f=sq[0];t=sq[-1];ca=0
  for a2,b2 in zip(sq,sq[1:]):
   if abs(a2//4-b2//4)==2:ca|=1<<md(a2,b2)
  cr=not k>>f&1 and CR[s]>>t&1
  ms.append((f|(t<<5)|(cr<<10),ca,x))
 ms.sort(key=lambda z:(-z[1].bit_count(),z[0]))
 bm=ms[0][0];bc=ms[0][1];bs=ms[0][2];N[0]=0
 for d in range(1,11):
  try:
   r=-1000000;w0=ms[0];a=-1000000;e=1000000
   ms.sort(key=lambda z:z[:2]!=(bm,bc))
   for z in ms:
    nb,nw,nk=mk(b,w,k,s,z[0],z[1])
    v=-sc(nb,nw,nk,1-s,d-1,-e,-a,0,0 if z[1] else q+1)
    if v>r:r=v;w0=z
    if v>a:a=v
   bm=w0[0];bc=w0[1];bs=w0[2]
  except X:break
 return bs
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 T.clear();KL=[0]*128;HY=[0]*2048
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
