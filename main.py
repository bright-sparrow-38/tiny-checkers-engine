import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL","")
RC=[(i//4,(i%4)*2+(i//4)%2) for i in range(32)]
IX={RC[i]:i for i in range(32)}
SQ=["abcdefgh"[c]+str(r+1) for r,c in RC]
NB=[[] for _ in range(32)]
for i,(r,c) in enumerate(RC):
 for dr in(-1,1):
  for dc in(-1,1):
   s=IX.get((r+dr,c+dc));j=IX.get((r+2*dr,c+2*dc))
   if s is not None:NB[i].append((dr,s,-1 if j is None else j))
def jmp(bd,i,pc,path,out):
 f=False
 for dr,s,j in NB[i]:
  if pc=="b" and dr<0:continue
  if pc=="w" and dr>0:continue
  if j<0 or bd[j]!=".":continue
  m=bd[s]
  if m=="." or m.lower()==pc.lower():continue
  bd[i]=".";bd[s]=".";cr=pc in "bw" and RC[j][0] in(0,7)
  bd[j]=pc.upper() if cr else pc
  path.append(j);f=True
  if cr:out.append(tuple(path))
  else:
   n=len(out);jmp(bd,j,pc,path,out)
   if len(out)==n:out.append(tuple(path))
  path.pop();bd[i]=pc;bd[s]=m;bd[j]="."
 return f
def moves(bd,side):
 caps=[]
 for i in range(32):
  pc=bd[i]
  if pc!="." and pc.lower()==side:jmp(bd,i,pc,[i],caps)
 if caps:return caps,True
 qs=[]
 for i in range(32):
  pc=bd[i]
  if pc=="." or pc.lower()!=side:continue
  for dr,s,j in NB[i]:
   if pc=="b" and dr<0:continue
   if pc=="w" and dr>0:continue
   if bd[s]==".":qs.append((i,s))
 return qs,False
def apply(bd,mv):
 bd=bd[:];pc=bd[mv[0]];bd[mv[0]]="."
 for a,b in zip(mv,mv[1:]):
  if abs(RC[a][0]-RC[b][0])==2:bd[IX[((RC[a][0]+RC[b][0])//2,(RC[a][1]+RC[b][1])//2)]]="."
 if pc=="b" and RC[mv[-1]][0]==7:pc="B"
 if pc=="w" and RC[mv[-1]][0]==0:pc="W"
 bd[mv[-1]]=pc;return bd
def ev(bd):
 s=0
 for i,ch in enumerate(bd):
  if ch==".":continue
  r,c=RC[i];mid=2 if 2<=c<=5 and 2<=r<=5 else 0
  sg=1 if ch in "bB" else -1;rr=r if sg>0 else 7-r
  if ch in "bw":s+=sg*(100+rr*5+mid+(4 if rr==0 else 0)+(10 if rr==6 else 0))
  else:s+=sg*(180+mid+3*sum(1 for _,t,_ in NB[i] if bd[t]=="."))
 return s
ND=[0];CAP=10000;TT={}
class AB(Exception):pass
def ordr(bd,mv,tm):
 def k(m):
  g=0
  for a,b in zip(m,m[1:]):
   if abs(RC[a][0]-RC[b][0])==2:
    x=bd[IX[((RC[a][0]+RC[b][0])//2,(RC[a][1]+RC[b][1])//2)]]
    g+=140 if x.isupper() else 100
  if bd[m[0]] in "bw" and RC[m[-1]][0] in(0,7):g+=60
  return (0 if m==tm else 1,-g,"".join(SQ[x] for x in m))
 return sorted(mv,key=k)
def sr(bd,side,dep,al,be,ncp,cx):
 ND[0]+=1
 if ND[0]>CAP:raise AB
 if ncp>=40:return 0
 mv,cap=moves(bd,side)
 if not mv:return -100000-dep
 tm=None
 if dep<=0:
  if not(cap and cx<12):
   v=ev(bd);return v if side=="b" else -v
 else:
  ky=("".join(bd),side,ncp);e=TT.get(ky)
  if e:
   tm=e[3]
   if e[0]>=dep:
    if e[2]==0:return e[1]
    if e[2]==1:al=max(al,e[1])
    else:be=min(be,e[1])
    if al>=be:return e[1]
 op="w" if side=="b" else "b";best=-2000000;bm=None;a0=al
 for m in ordr(bd,mv,tm):
  v=-sr(apply(bd,m),op,dep-1,-be,-al,0 if cap else ncp+1,cx+1 if dep<=0 else cx)
  if v>best:best=v;bm=m
  if best>al:al=best
  if al>=be:break
 if dep>0:TT[ky]=(dep,best,0 if a0<best<be else 1 if best>=be else 2,bm)
 return best
def iscap(m):return any(abs(RC[a][0]-RC[b][0])==2 for a,b in zip(m,m[1:]))
def choose(pos,legal):
 p=pos.split();bd=list(p[0]);side=p[1];ncp=int(p[2]) if len(p)>2 else 0
 cand=[]
 for s in legal:
  cand.append((s,tuple(IX[(int(s[i+1])-1,ord(s[i])-97)] for i in range(0,len(s),2))))
 op="w" if side=="b" else "b";best=cand[0][0]
 for dep in(3,5,7,9,11,13):
  ND[0]=0;bv=-2000000;bm=best;al=-2000000
  try:
   for s,m in cand:
    v=-sr(apply(bd,m),op,dep-1,-2000000,-al,0 if iscap(m) else ncp+1,0)
    if v>bv:bv=v;bm=s
    if bv>al:al=bv
  except AB:break
  best=bm
 return best
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(str(e.code))
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   try:m=choose(g["position"],g["legal_moves"])
   except Exception:m=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":m})
if __name__=="__main__":main()
