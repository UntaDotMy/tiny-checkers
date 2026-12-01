import os,json,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL","")
OP=R.build_opener(R.ProxyHandler({}))
NB=[]
for s in range(32):
 r=s//4;f=2*(s%4)+(r&1);d=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r1,f1=r+dr,f+df;r2,f2=r+2*dr,f+2*df
  d.append((4*r1+f1//2 if 0<=r1<8 and 0<=f1<8 else -1,4*r2+f2//2 if 0<=r2<8 and 0<=f2<8 else -1))
 NB.append(d)
ADV=[0,0,2,4,7,11,16,0]
KV=200
TD=77
MT=[0,100,KV,100,KV]
EV=[[0]*32 for _ in range(5)]
for p in(1,2,3,4):
 for s in range(32):
  w=p>2;t=s if w else 31-s;r=t//4;f=2*(t%4)+(r&1)
  if p%2:
   v=100+ADV[7-r]+(3 if 2<=r<6 and 2<=f<6 else 0)-(1 if f in(0,7) else 0)
   if r==7:v+=8 if f in(1,5) else 4 if f==3 else 0
  else:v=KV+3*(min(f,7-f)+min(r,7-r))-6
  EV[p][s]=v if w else -v
def ev(b):
 sc=0;ms=0;n=0
 for s in range(32):
  p=b[s]
  if p:sc+=EV[p][s];ms+=MT[p] if p>2 else -MT[p];n+=1
 t=ms*(24-n)
 return sc+(t//TD if t>=0 else -(-t//TD))
def mid(x,y):
 r1,f1=x//4,2*(x%4)+(x//4&1);r2,f2=y//4,2*(y%4)+(y//4&1)
 return 4*((r1+r2)//2)+((f1+f2)//2)//2
def caps(b,p,s,path,out):
 for d in(range(4) if p%2==0 else range(2) if p<3 else range(2,4)):
  a,j=NB[s][d]
  if j>=0 and not b[j] and b[a] and (b[a]<3)!=(p<3):
   v=b[a];b[a]=0;b[s]=0;b[j]=p
   if p%2 and (j<4 or j>27):out.append(path+[j])
   else:
    n0=len(out);caps(b,p,j,path+[j],out)
    if len(out)==n0:out.append(path+[j])
   b[a]=v;b[s]=p;b[j]=0
def gen(b,side):
 out=[];mine=(1,2) if side==0 else (3,4)
 for s in range(32):
  if b[s] in mine:caps(b,b[s],s,[s],out)
 if out:return out,1
 for s in range(32):
  p=b[s]
  if p in mine:
   for d in(range(4) if p%2==0 else range(2) if side==0 else range(2,4)):
    a=NB[s][d][0]
    if a>=0 and not b[a]:out.append([s,a])
 return out,0
def apply(b,mv):
 p=b[mv[0]];b[mv[0]]=0;cap=0
 for x,y in zip(mv,mv[1:]):
  if abs(x-y)>6:b[mid(x,y)]=0;cap=1
 if p==1 and mv[-1]>27:p=2
 if p==3 and mv[-1]<4:p=4
 b[mv[-1]]=p
 return cap
TT={};KIL={};INF=10**9;nd=0;BUD=0
class Out(Exception):pass
def srch(b,side,dep,al,be,ncp,ply):
 global nd
 nd+=1
 if nd>BUD:raise Out
 if ncp>=40:return 0
 mv,cp=gen(b,side)
 if not mv:return -100000-dep
 if dep<=0 and not cp:
  v=ev(b);return v if side else -v
 key=bytes(b)+bytes([side]);ent=TT.get(key);tm=ent[3] if ent else None
 if ent and ent[0]>=dep:
  v0=ent[1]
  if ent[2]==0:return v0
  if ent[2]==1:al=max(al,v0)
  else:be=min(be,v0)
  if al>=be:return v0
 def rank(m):
  if tm and m==tm:return 1<<30
  if abs(m[0]-m[1])>6:return(1<<20)+(130 if b[mid(m[0],m[1])]in(2,4) else 100)
  if m in KIL.get(ply,()):return 1<<10
  return 0
 mv.sort(key=rank,reverse=True)
 best=-INF;bm=None;a0=al
 for m in mv:
  nb=b[:];c=apply(nb,m)
  v=-srch(nb,1-side,dep-1 if dep>0 else 0,-be,-al,0 if c else ncp+1,ply+1)
  if v>best:best=v;bm=m
  if v>al:al=v
  if al>=be:
   if not cp:KIL[ply]=(m,KIL.get(ply,(None,None))[0])
   break
 TT[key]=(dep,best,2 if best<=a0 else 1 if best>=be else 0,bm)
 return best
def choose(b,side,ncp):
 global nd,BUD
 mv,cp=gen(b,side)
 if len(mv)==1:return mv[0]
 n=sum(1 for p in b if p)
 BUD=16000 if n>12 else 30000 if n>8 else 45000
 TT.clear();KIL.clear();nd=0
 best=mv[0];dep=1
 while dep<64:
  try:
   al=-INF;bm=None
   mv.sort(key=lambda m:0 if m==best else 1)
   for i,m in enumerate(mv):
    nb=b[:];c=apply(nb,m)
    v=-srch(nb,1-side,dep-1,-INF,-al,0 if c else ncp+1,1)
    if bm is None or v>al:al=v;bm=m
  except Out:break
  best=bm;dep+=1
 return best
def post(pth,o):
 q=R.Request(E+pth,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 return json.loads(OP.open(q).read())
def nm(s):return"abcdefgh"[2*(s%4)+(s//4&1)]+str(s//4+1)
def main():
 while True:
  g=post("/game",{})
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   ps=g["position"].split()
   b=[{"b":1,"B":2,"w":3,"W":4,".":0}[c] for c in ps[0]]
   m=choose(b,0 if ps[1]=="b" else 1,int(ps[2]))
   g=post("/move",{"game":g["game"],"move":"".join(nm(x) for x in m)})
if __name__=="__main__":main()
