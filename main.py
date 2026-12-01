import os,json,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
def call(p,d):
 q=u.Request(E+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q,timeout=30)as r:return json.load(r)
INF=10000;BUD=6000;N=0;TT={}
def ds(p):return(7,9,-7,-9)if abs(p)==2 else((7,9)if p>0 else(-7,-9))
def K(b,m):return(-(len(m)-1 if abs(m[1]-m[0])in(14,18)else 0),not(abs(b[m[0]])==1 and(m[-1]>>3)==(7 if b[m[0]]>0 else 0)),abs(b[m[0]])==2)
def caps(b,s,p,path,out):
 f=s&7;r=s>>3;h=0
 for d in ds(p):
  if d==7 and(f<2 or r>5):continue
  if d==9 and(f>5 or r>5):continue
  if d==-7 and(f>5 or r<2):continue
  if d==-9 and(f<2 or r<2):continue
  m=s+d;t=s+2*d
  if b[t] or b[m]*p>=0:continue
  h=1
  if abs(p)==1 and(t>>3)==(7 if p>0 else 0):out.append(path+(t,));continue
  v=b[m];b[m]=0;b[s]=0;b[t]=p;caps(b,t,p,path+(t,),out);b[t]=0;b[m]=v;b[s]=p
 if not h and len(path)>1:out.append(path)
def moves(b,t):
 c=[]
 for i,p in enumerate(b):
  if p*t>0:caps(b,i,p,(i,),c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*t>0:
   f=i&7;r=i>>3
   for d in ds(p):
    if d==7 and(f==0 or r==7):continue
    if d==9 and(f==7 or r==7):continue
    if d==-7 and(f==7 or r==0):continue
    if d==-9 and(f==0 or r==0):continue
    j=i+d
    if not b[j]:m.append((i,j))
 return m
TAB={}
for p in(1,2,-1,-2):
 v=[]
 for i in range(64):
  r=i>>3;f=i&7;x=175 if abs(p)==2 else 100
  if abs(p)==1:
   x+=r*4 if p>0 else(7-r)*4
   if(p>0 and r==0)or(p<0 and r==7):x+=6
   if 2<f<5:x+=3
  elif 2<=r<=5 and 2<=f<=5:x+=6
  v.append(x)
 TAB[p]=v
def ev(b,t):
 s=0
 for i,p in enumerate(b):
  if p:s+=TAB[p][i] if p>0 else-TAB[p][i]
 return s*t
def do(b,m):
 p=b[m[0]];b[m[0]]=0;cap=[];a=m[0];cr=0
 for x in m[1:]:
  if abs(x-a)in(14,18):
   q=(a+x)//2;cap.append((q,b[q]));b[q]=0
  a=x
 if abs(p)==1 and(m[-1]>>3)==(7 if p>0 else 0):p*=2;cr=1
 b[m[-1]]=p
 return cap,cr
def undo(b,m,cap,cr):
 p=b[m[-1]]
 if cr:p//=2
 b[m[-1]]=0;b[m[0]]=p
 for q,v in cap:b[q]=v
def qc(b,t,a,be,pl):
 global N;N+=1
 if N>BUD:raise TimeoutError
 ms=moves(b,t)
 if not ms:return -INF+pl
 if abs(ms[0][1]-ms[0][0])not in(14,18):return ev(b,t)
 bv=-INF
 for m in ms:
  c,cr=do(b,m)
  try:v=-qc(b,-t,-be,-a,pl+1)
  finally:undo(b,m,c,cr)
  if v>bv:bv=v
  if v>a:a=v
  if a>=be:break
 return bv
def sr(b,t,d,a,be,pl):
 global N;N+=1
 if N>BUD:raise TimeoutError
 ms=moves(b,t)
 if not ms:return -INF+pl
 if d<=0:
  if abs(ms[0][1]-ms[0][0])in(14,18):return qc(b,t,a,be,pl)
  return ev(b,t)
 k=(tuple(b),t);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ao=a;ms.sort(key=lambda m:K(b,m));bv=-INF
 for m in ms:
  c,cr=do(b,m)
  try:v=-sr(b,-t,d-1,-be,-a,pl+1)
  finally:undo(b,m,c,cr)
  if v>bv:bv=v
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,1 if bv>=be else 2 if bv<=ao else 0,bv)
 return bv
def root(b,t,ms):
 if len(ms)==1:return ms[0]
 global N;N=0;TT.clear();best=ms[0]
 for d in range(1,64):
  cur=None;bv=-INF
  try:
   for m in sorted(ms,key=lambda m:K(b,m)):
    c,cr=do(b,m)
    try:v=-sr(b,-t,d-1,-INF,INF,1)
    finally:undo(b,m,c,cr)
    if v>bv:bv=v;cur=m
  except TimeoutError:break
  if cur is None:break
  best=cur
 return best
def sq(n):return 'abcdefgh'[n&7]+str((n>>3)+1)
def parse(s):
 b=[0]*64
 for i,ch in enumerate(s[:32]):
  w=i//4;b[w*8+(i%4)*2+(w%2)]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 return b
if __name__=='__main__':
 while 1:
  g=call('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   p=g['position'];b=parse(p);t=1 if p.split()[1]=='b' else-1
   m=root(b,t,moves(b,t));g=call('/move',{'game':g['game'],'move':''.join(sq(x)for x in m)})
