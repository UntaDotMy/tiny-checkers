import os,json
from urllib.request import Request,urlopen
E=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
def post(p,d):
 return json.loads(urlopen(Request(E+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"}),timeout=30).read())
ST=[[] for _ in range(32)]
JP=[[] for _ in range(32)]
MID={}
def NM(s):
 r,k=divmod(s,4);return "abcdefgh"[2*k+(r&1)]+str(r+1)
for s in range(32):
 r,k=divmod(s,4);f=2*k+(r&1)
 for df in(-1,1):
  for dr in(-1,1):
   f1,r1=f+df,r+dr
   if 0<=f1<8 and 0<=r1<8:
    t=r1*4+f1//2;ST[s].append((t,dr))
    f2,r2=f+2*df,r+2*dr
    if 0<=f2<8 and 0<=r2<8:JP[s].append((t,r2*4+f2//2,dr));MID[(s,r2*4+f2//2)]=t
MB=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
KB=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
ET={'b':MB,'B':KB,'w':[-MB[31-s] for s in range(32)],'W':[-KB[s] for s in range(32)],'.':[0]*32}
MT={'b':100,'B':200,'w':-100,'W':-200,'.':0}
def ev(B):
 m=0;v=0;n=0
 for s in range(32):
  c=B[s];m+=MT[c];v+=ET[c][s];n+=c!='.'
 return v+int(m*(24-n)/77)
def caps(B,s,path,res,en):
 p=B[s];kg=p.isupper();fw=1 if p=='b' else -1;hit=False
 for t,j,dr in JP[s]:
  if (kg or dr==fw) and B[t] in en and B[j]=='.':
   q=B[t];B[t]='.';B[j]=p;B[s]='.';hit=True
   if (p=='b' and j>27) or (p=='w' and j<4):res.append(path+[j])
   else:caps(B,j,path+[j],res,en)
   B[s]=p;B[t]=q;B[j]='.'
 if not hit and len(path)>1:res.append(path)
def gen(B,sd):
 own='bB' if sd=='b' else 'wW';en='wW' if sd=='b' else 'bB';res=[]
 for s in range(32):
  if B[s] in own:caps(B,s,[s],res,en)
 if res:return res
 for s in range(32):
  p=B[s]
  if p in own:
   kg=p.isupper();fw=1 if p=='b' else -1
   for t,dr in ST[s]:
    if (kg or dr==fw) and B[t]=='.':res.append([s,t])
 return res
def apl(B,mv):
 B=B[:];p=B[mv[0]];B[mv[0]]='.';cp=False
 for a,b in zip(mv,mv[1:]):
  if abs(a//4-b//4)==2:B[MID[(a,b)]]='.';cp=True
 if p=='b' and mv[-1]>27:p='B'
 if p=='w' and mv[-1]<4:p='W'
 B[mv[-1]]=p;return B,cp
def cval(B,mv):
 v=0
 for a,b in zip(mv,mv[1:]):
  if abs(a//4-b//4)==2:v+=130 if B[MID[(a,b)]].isupper() else 100
 return v
TT={};ND=[0];BD=[16000];KL={}
class TO(Exception):pass
def qs(B,sd,a,b,q,y):
 ND[0]+=1
 if ND[0]>BD[0]:raise TO
 if q>=40:return 0
 ms=gen(B,sd)
 if not ms:return -100000+y
 if abs(ms[0][0]//4-ms[0][1]//4)!=2:return ev(B) if sd=='b' else -ev(B)
 ms.sort(key=lambda m:-cval(B,m))
 v=-10**9
 for mv in ms:
  B2,cp=apl(B,mv);s=-qs(B2,'w' if sd=='b' else 'b',-b,-a,0,y+1)
  if s>v:v=s
  if v>a:a=v
  if a>=b:break
 return v
def neg(B,sd,d,a,b,q,y):
 ND[0]+=1
 if ND[0]>BD[0]:raise TO
 if q>=40:return 0
 ms=gen(B,sd)
 if not ms:return -100000+y
 if d<=0:return qs(B,sd,a,b,q,y)
 key=(''.join(B),sd);tt=TT.get(key);a0=a;b0=b
 if tt and tt[0]>=d:
  if tt[2]==0:return tt[1]
  if tt[2]==2:a=max(a,tt[1])
  else:b=min(b,tt[1])
  if a>=b:return tt[1]
 op='w' if sd=='b' else 'b';kl=KL.get(y)
 ms.sort(key=lambda m:(bool(tt and tt[3] and tuple(m)==tt[3]),abs(m[0]//4-m[1]//4)==2,cval(B,m) if abs(m[0]//4-m[1]//4)==2 else (500 if kl and tuple(m)==kl else 0)),reverse=True)
 v=-10**9;bm=None
 for mv in ms:
  B2,cp=apl(B,mv);s=-neg(B2,op,d-1,-b,-a,0 if cp else q+1,y+1)
  if s>v:v=s;bm=mv
  if v>a:a=v
  if a>=b:
   if abs(mv[0]//4-mv[1]//4)!=2:KL[y]=tuple(mv)
   break
 fl=1 if v<=a0 else 2 if v>=b0 else 0
 if len(TT)<400000:TT[key]=(d,v,fl,tuple(bm) if bm else None)
 return v
def choose(B,sd,q):
 ms=gen(B,sd)
 if not ms:return None
 if len(ms)==1:return ms[0]
 n=32-B.count('.')
 BD[0]=16000 if n>12 else 30000 if n>8 else 45000
 ND[0]=0;best=ms[0];KL.clear()
 try:
  for d in range(2,80):
   a=-10**9;bv=-10**9;bm=best
   for mv in ms:
    B2,cp=apl(B,mv);s=-neg(B2,'w' if sd=='b' else 'b',d-1,-10**9,-a,0 if cp else q+1,1)
    if s>bv:bv=s;bm=mv
    if s>a:a=s
   best=bm
 except TO:pass
 return best
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  ps=g["position"].split();B=list(ps[0]);mv=choose(B,ps[1],int(ps[2]))
  s="".join(NM(x) for x in mv) if mv else g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":s})
