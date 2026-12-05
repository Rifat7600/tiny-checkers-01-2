import os,json,urllib.request as u
E=os.environ;U=E['MAKEFUN_ENV_URL']
def post(p,d):
 r=u.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 try:return json.load(u.urlopen(r))
 except Exception as e:return{'err':1}
N=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=i%4*2+(r&1)
 for a in(-1,1):
  for b in(-1,1):
   r2=r+a;f2=f+b
   if 0<=r2<8 and 0<=f2<8:
    j=r2*4+(f2-(r2&1))//2;r3=r+2*a;f3=f+2*b
    k=r3*4+(f3-(r3&1))//2 if 0<=r3<8 and 0<=f3<8 else-1
    N[i].append((j,k))
def nm(i):return chr(97+i%4*2+(i//4&1))+str(i//4+1)
def parse(p):
 b=[0]*32
 for i,c in enumerate(p[:32]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return b
def jumps(b,s,i,pt):
 o=[]
 for j,k in N[i]:
  if k>=0 and b[j]*s<0 and not b[k] and(abs(b[i])==2 or(k//4-i//4)*s>0):
   c=b[:];v=c[i];c[i]=0;c[j]=0;r=k//4
   if abs(v)==1 and(r==7 if s>0 else r==0):c[k]=2*s;o.append(pt+[k])
   else:
    c[k]=v;z=jumps(c,s,k,pt+[k]);o+=z if z else[pt+[k]]
 return o
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=jumps(b,s,i,[i])
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j,k in N[i]:
    if not b[j] and(abs(p)==2 or(j//4-i//4)*s>0):q.append([i,j])
 return q
def app(b,pt):
 c=b[:];v=c[pt[0]]
 for a,z in zip(pt,pt[1:]):
  c[a]=0
  if abs(z//4-a//4)==2:
   r=(a//4+z//4)//2;f=((a%4)*2+(a//4&1)+(z%4)*2+(z//4&1))//2;c[r*4+(f-(r&1))//2]=0
  c[z]=v
 r=pt[-1]//4
 if abs(v)==1 and(r==7 if v>0 else r==0):c[pt[-1]]=2*(1 if v>0 else-1)
 return c
def ev(b,s,nm):
 t=0;a=0;c=0
 for i,p in enumerate(b):
  if p:
   c+=1;r=i//4;f=i%4*2+(r&1);v=100 if abs(p)==1 else 130;u=v
   if abs(p)==1:v+=(r if p>0 else 7-r)*4+(6 if(r==0 and p>0)or(r==7 and p<0)else 0)+(3 if 2<=f<=5 else 0)
   elif 2<=f<=5 and 2<=r<=5:v+=4
   t+=v if p>0 else-v;a+=u if p>0 else-u
 t+=3*nm
 if c<=8:t+=a//3
 return t*s
ND=[0];LIM=50000;TT={};K=[0]*18
class A(Exception):pass
def S(b,s,d,a,be,nc):
 ND[0]+=1
 if ND[0]>LIM:raise A
 if nc>=40:return 0
 ms=gen(b,s)
 if not ms:return-9999-d
 if d<=0:
  v=ev(b,s,len(ms))
  if v>=be:return v
  a=max(a,v)
  if abs(ms[0][1]//4-ms[0][0]//4)!=2:return a
 k=(tuple(b),s,d,nc);e=TT.get(k);a0=a;be0=be
 if e and e[2]>=d:
  if e[1]==0:return e[0]
  if e[1]==1 and e[0]>=be:return e[0]
  if e[1]==2 and e[0]<=a:return e[0]
  if e[1]==1:a=max(a,e[0])
  if e[1]==2:be=min(be,e[0])
 bm=None;km=(K[2*d],K[2*d+1])if d>0 else(0,0)
 for m in sorted(ms,key=lambda m:(m!=e[3]if e else 1,m not in km,-len(m))):
  n2=0 if abs(m[1]//4-m[0]//4)==2 else nc+1
  v=-S(app(b,m),-s,d-1,-be,-a,n2)
  if v>=be:
   TT[k]=(v,1,d,m)
   if d>0 and len(m)==2:
    if K[2*d]!=m:K[2*d+1]=K[2*d];K[2*d]=m
   return v
  if v>a:a=v;bm=m
 TT[k]=(a,0 if a>a0 and a<be0 else(2 if a<=a0 else 1),d,bm)
 return a
def best(b,s,nc):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0];bv=-10**9;ND[0]=0
 for d in range(1,9):
  try:
   lo=bv
   for m in[bm]+[x for x in ms if x!=bm]:
    n2=0 if abs(m[1]//4-m[0]//4)==2 else nc+1
    v=-S(app(b,m),-s,d-1,-10**9,-lo,n2)
    if v>lo:lo=v;bm=m
   bv=lo
  except A:break
 return bm
def main():
 er=0
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  if 'err'in g:
   er+=1
   if er>5:break
   continue
  er=0
  while g.get('status')=='your_move':
   b=parse(g['position']);ps=g['position'].split();s=1 if ps[1]=='b' else-1
   mv=''.join(nm(i)for i in best(b,s,int(ps[2])))
   r=post('/move',{'game':g['game'],'move':mv})
   if 'err'in r:
    lm=g.get('legal_moves')or[]
    if lm:r=post('/move',{'game':g['game'],'move':lm[0]})
   g=r
main()
