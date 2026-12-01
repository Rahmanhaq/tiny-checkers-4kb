import json as j,os
from urllib.request import*
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=Request(U+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q)as x:return j.load(x)
 except Exception as e:raise SystemExit(f"{p}: {e}")
Q=[(r+2)*10+f+1 for r in range(8)for f in range(8)if(r+f)%2==0]
A=["abcdefgh"[(q%10-1)%8]+str(q//10-1)for q in range(120)]
I={A[q]:q for q in Q}
M=[100+4*(q//10-2)if q in Q else 0 for q in range(120)]
K=[260+(4 if q in(54,55,64,65)else 0)if q in Q else 0 for q in range(120)]
def ev(b):
 t=0
 for q in Q:
  p=b[q]
  if p==1:t+=M[q]
  elif p==2:t+=K[q]
  elif p==3:t-=M[119-q]
  elif p==4:t-=K[119-q]
 return t
def jp(b,s,q,p,pa,ca,o):
 a=0
 for d in((9,11)if s==0 else(-9,-11))if p&1 else(9,11,-9,-11):
  m=q+d;t=q+2*d;v=b[m]
  if 0<v<5 and(v-1)//2!=s and not b[t]:
   a=1;b[q]=0;b[m]=0;b[t]=p
   if p&1 and(t>89 if s==0 else t<29):o.append((pa+(t,),ca+(m,)))
   else:jp(b,s,t,p,pa+(t,),ca+(m,),o)
   b[q]=p;b[m]=v;b[t]=0
 if not a and len(pa)>1:o.append((pa,ca))
def gn(b,s):
 o=[]
 for q in Q:
  p=b[q]
  if p>0 and(p-1)//2==s:jp(b,s,q,p,(q,),(),o)
 if o:return o
 for q in Q:
  p=b[q]
  if p>0 and(p-1)//2==s:
   for d in((9,11)if s==0 else(-9,-11))if p&1 else(9,11,-9,-11):
    t=q+d
    if b[t]==0:o.append(((q,t),()))
 return o
def ap(b,m):
 n=b[:];p=n[m[0][0]];n[m[0][0]]=0
 for c in m[1]:n[c]=0
 q=m[0][-1]
 if p&1 and(q>89 or q<29):p+=1
 n[q]=p;return n
T={};N=[0];H={};Y={}
class X(Exception):pass
def sc(b,s,d,a,e,y):
 N[0]+=1
 if N[0]>20000:raise X
 if d<=0:
  m=gn(b,s)
  if not m:return-100000
  if not m[0][1]:return ev(b)if s==0 else-ev(b)
 else:
  m=gn(b,s)
  if not m:return-100000
  k=(bytes(b),s);v=T.get(k)
  if v and v[0]>=d:
   if v[2]==0:return v[1]
   if v[2]==1 and v[1]>a:a=v[1]
   elif v[2]==2 and v[1]<e:e=v[1]
   if a>=e:return v[1]
 if m[0][1]:m.sort(key=lambda z:-len(z[1]))
 else:m.sort(key=lambda z:-Y.get(z,0))
 if d>0 and v and v[3] and v[3] in m:m.remove(v[3]);m.insert(0,v[3])
 h=H.get(y)
 if h and h in m:m.remove(h);m.insert(0,h)
 B=-1000000;f=2;w=None
 for z in m:
  r=-sc(ap(b,z),1-s,d-1,-e,-a,y+1)
  if r>B:B=r;w=z
  if B>a:a=B
  if a>=e:
   f=1
   if d>0:H[y]=z;Y[z]=Y.get(z,0)+d*d
   break
 else:f=0
 if d>0:T[k]=(d,B,f,w)
 return B
def ps(p):
 f=p.split();b=[5]*120
 for i,c in enumerate(f[0]):
  r=i//4;l=(i%4)*2+r%2;b[(r+2)*10+l+1]='.bBwW'.index(c)
 return b,0 if f[1]=='b' else 1
def ch(p,lg):
 b,s=ps(p)
 if len(lg)==1:return lg[0]
 ms=[]
 for x in lg:
  pa=tuple(I[x[i:i+2]]for i in range(0,len(x),2));ca=[]
  for a,z in zip(pa,pa[1:]):
   if abs(z-a)in(18,22):ca.append((a+z)//2)
  ms.append((pa,tuple(ca)))
 ms.sort(key=lambda z:-len(z[1]))
 bm=ms[0];N[0]=0
 for d in range(2,11):
  try:
   r=-1000000;w=ms[0];a=-1000000;e=1000000
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   for z in ms:
    v=-sc(ap(b,z),1-s,d-1,-e,-a,0)
    if v>r:r=v;w=z
    if v>a:a=v
   bm=w
  except X:break
 return"".join(A[q]for q in bm[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
