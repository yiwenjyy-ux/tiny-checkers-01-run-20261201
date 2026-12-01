import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def N(i,dr,df):
 r=i//4;f=(i%4)*2+r%2;R=r+dr;F=f+df
 return R*4+(F-R%2)//2 if 0<=R<8 and 0<=F<8 and (R+F)%2==0 else -1
def SQ(i):
 r=i//4;return "abcdefgh"[(i%4)*2+r%2]+str(r+1)
def PS(s):
 f=ord(s[0])-97;r=int(s[1])-1
 return r*4+(f-r%2)//2 if (r+f)%2==0 else -1
def gen(B,s):
 cap=[];q=[]
 def dfs(p,bd,pa,pc):
  mv=0;ds=((s,-1),(s,1)) if abs(pc)==1 else ((1,-1),(1,1),(-1,-1),(-1,1))
  for dr,df in ds:
   m=N(p,dr,df);e=N(p,2*dr,2*df)
   if m>=0 and e>=0 and bd[m]*s<0 and bd[e]==0:
    c=bd[:];c[p]=0;c[m]=0;c[e]=pc
    if (pc==1 and e//4==7) or (pc==-1 and e//4==0):
     c[e]=2 if pc>0 else -2;cap.append(tuple(pa+[e]))
    else:dfs(e,c,pa+[e],pc)
    mv=1
  if not mv and len(pa)>1:cap.append(tuple(pa))
 for i,v in enumerate(B):
  if v*s>0:
   ds=((s,-1),(s,1)) if abs(v)==1 else ((1,-1),(1,1),(-1,-1),(-1,1))
   for dr,df in ds:
    j=N(i,dr,df)
    if j>=0 and B[j]==0:q.append((i,j))
   dfs(i,B[:],[i],v)
 return cap or q
def do(B,m):
 C=B[:];p=C[m[0]];C[m[0]]=0
 for a,b in zip(m,m[1:]):
  ra=a//4;fa=(a%4)*2+ra%2;rb=b//4;fb=(b%4)*2+rb%2
  if abs(ra-rb)==2:C[((ra+rb)//2)*4+(((fa+fb)//2)-((ra+rb)//2)%2)//2]=0
 C[m[-1]]=p;r=m[-1]//4
 if p==1 and r==7:C[m[-1]]=2
 if p==-1 and r==0:C[m[-1]]=-2
 return C
def ev(B):
 M=T=S=0
 for i,p in enumerate(B):
  if p:
   r=i//4;f=(i%4)*2+r%2;T+=1;c=3*(3-abs(3-f))+3*(3-abs(3-r))
   if p==1:M+=100;S+=6*r+(r==0)*4+(3-abs(3-f))
   elif p==2:M+=210;S+=c
   elif p==-1:M-=100;S-=6*(7-r)+(r==7)*4+(3-abs(3-f))
   else:M-=210;S-=c
 return S+M*(24-T)//48
class Cut(Exception):pass
TT={};NS=[0];QC=[0];BUD=12000
def J(m):return any(abs(m[i+1]//4-m[i]//4)==2 for i in range(len(m)-1))
def neg(B,s,d,a,b,pl):
 if pl>=40:return 0
 NS[0]+=1
 if NS[0]>BUD:raise Cut
 mv=gen(B,s)
 if not mv:return -10000+(9-d)
 if d==0:
  cp=[m for m in mv if J(m)]
  if cp:
   bv=-10**6
   for m in cp:
    if QC[0]>=2000:raise Cut
    QC[0]+=1;v=-neg(do(B,m),-s,0,-b,-a,0)
    if v>bv:bv=v
   return bv
  return s*ev(B)
 k=(tuple(B),s,d)
 if k in TT:
  v,f,bm=TT[k]
  if f==0:return v
  if f==1:a=max(a,v)
  else:b=min(b,v)
  if a>=b:return v
 bm=TT.get(k,(None,0,None))[2];od=[]
 if bm:od.append(bm)
 cp=sorted([m for m in mv if J(m)],key=lambda m:-len(m));od+=cp
 od+=[m for m in mv if m not in cp and ((s==1 and m[-1]//4==7) or (s==-1 and m[-1]//4==0))]
 for m in mv:
  if m not in od:od.append(m)
 v=-10**6;bt=None;ao,bo=a,b
 for m in od:
  v2=-neg(do(B,m),-s,d-1,-b,-a,0 if J(m) else pl+1)
  if v2>v:v,bt=v2,m
  a=max(a,v)
  if a>=b:break
 TT[k]=(v,2 if v<=ao else 1 if v>=bo else 0,bt)
 if len(TT)>200000:TT.clear()
 return v
def best(B,s,pl,legal):
 if len(legal)==1:return legal[0]
 bm=legal[0];NS[0]=0
 for d in range(1,10):
  QC[0]=0
  try:
   bv=-10**6
   for m in legal:
    cp=J(m);sc=-neg(do(B,m),-s,d-1,-10**6,10**6,0 if cp else pl+1)
    if cp and pl>=36 and sc<300:sc+=5
    if sc>bv:bv,bm=sc,m
  except Cut:break
 return bm
def post(p,b):
 try:
  q=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
  with urllib.request.urlopen(q) as r:return json.load(r)
 except (urllib.error.HTTPError,urllib.error.URLError):return None
def parse(pos):
 bs,ss,ps=pos.split();mp={"b":1,"B":2,"w":-1,"W":-2,".":0}
 return [mp[c] for c in bs],1 if ss=="b" else -1,int(ps)
def run():
 while True:
  g=post("/game",{})
  if not g or g.get("status")=="done":break
  while g.get("status")=="your_move":
   B,s,pl=parse(g["position"]);legal=g["legal_moves"]
   try:mv=best(B,s,pl,[tuple(PS(x[i:i+2]) for i in range(0,len(x),2)) for x in legal])
   except Exception:mv=None
   ms="".join(SQ(i) for i in mv) if mv else legal[0]
   if ms not in legal:ms=legal[0]
   g2=post("/move",{"game":g["game"],"move":ms})
   if g2 is None:g2=post("/move",{"game":g["game"],"move":legal[0]})
   if g2 is None:g={"status":"over"};break
   g=g2
if __name__=="__main__":run()
