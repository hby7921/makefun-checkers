import os,json,urllib.request as U
from urllib.error import HTTPError

O=[1<<((9*r+1)//2+c) for r in range(8) for c in range(4)]
P=sum(O);V=sum(O[28:]),sum(O[:4])
W,X,Y=[sum(s for i,s in enumerate(O) if i//4&j) for j in (1,2,4)]
Z=sum(s for i,s in enumerate(O) if 8<=i<24 and 0<i%4<3)
G=[[[(1<<j,(1<<(j+d))&P if j+d>=0 else 0) for d in D if (j:=i+d)>=0 and P>>j&1]
 for i in range(36)] for D in ((4,5),(-4,-5),(4,5,-4,-5))]
I={chr(97+i%4*2+i//4%2)+str(i//4+1):s.bit_length()-1 for i,s in enumerate(O)}
E={1<<i:{1<<j:max(abs(ord(a)-ord(c)),abs(ord(b)-ord(d))) for (c,d),j in I.items()}
 for (a,b),i in I.items()}

def cap(p,o,k,t,s,m,w,L):
 f=0
 e=P^(p|o)
 a=k&s
 for b,c in G[2 if a else t][s.bit_length()-1]:
  if b&o and c&e:
   f=1
   q=p^s^c
   r=o^b
   z=k&~(s|b)
   if a:z|=c
   n=m*64+c.bit_length()-1
   v=w+5+4*bool(k&b)
   if not a and c&V[t]:L.append((n,q,r,z|c,v))
   elif not cap(q,r,z,t,c,n,v,L):L.append((n,q,r,z,v))
 return f

def ev(p,o,k,t,h,f):
 x=p&~k
 y=o&~k
 u=x|y
 n=p.bit_count()
 m=o.bit_count()
 d=n-m
 a,b=(y,x) if t else (x,y)
 v=3*((u&W).bit_count()+2*(u&X).bit_count()+4*(u&Y).bit_count()-7*b.bit_count())
 v+=7*((a&V[1]).bit_count()-(b&V[0]).bit_count())
 g=max(0,10-n-m)
 s=100*d+(80+2*g)*(d-x.bit_count()+y.bit_count())+(1-2*t)*v
 s+=(8+g)*((p&k&Z).bit_count()-(o&k&Z).bit_count())
 s+=6*((p&Z).bit_count()-(o&Z).bit_count())
 if not u and d and min(n,m)==1:
  a,b=(p,o) if d>0 else (o,p)
  e=E[b]
  j=7 if d>0 else -7
  while a:
   i=a&-a
   a^=i
   s-=j*e[i]
 return (s*(48-h)+h*(20-40*(t==Q)))//48+min(8,f.bit_count())+1

def ab(p,o,k,t,h,d,a,b,l):
 global N
 if not N:raise StopIteration
 N-=1
 key=p,o,k,t,h
 D,v,f,m=T.get(key,(-1,0,0,0))
 if D>=d:
  v-=l*((v>8000)-(v<-8000))
  if not f or f==1 and v>=b or f==-1 and v<=a:return v
 y=p if t else p&k
 x=p if not t else p&k
 e=P^(p|o)
 c=((x<<4&o)&(e>>4))>>4|((x<<5&o)&(e>>5))>>5|((y>>4&o)&(e<<4))<<4|((y>>5&o)&(e<<5))<<5
 if not c:
  f=(x<<4|x<<5|y>>4|y>>5)&e
  if not f:return l-9000
 if h>=40:return 20-40*(t==Q)
 if not c and not d:
  v=ev(p,o,k,t,h,f)
  if D<0:T[key]=0,v,0,0
  return v
 L=[]
 s=c or p
 while s:
  i=s&-s
  s^=i
  j=i.bit_length()-1
  if c:cap(p,o,k,t,i,64+j,0,L)
  else:
   u=i&k
   for v,_ in G[2 if u else t][j]:
    if v&e:L.append(((64+j)*64+v.bit_length()-1,p^i^v,o,(k^u)|(v if u or v&V[t] else 0),0))
 if not l:
  L=[z for z in L if z[0] in J]
  if len(L)!=len(J):raise ValueError
 if len(L)>1:L.sort(key=lambda z:(z[0]==m,z[4],z[0]==K[l],H.get((t,z[0]),0)),reverse=True)
 a0=a
 s=-9999
 dd=max(0,d-1)
 hh=0 if c else h+1
 for m,q,r,z,w in L:
  args=r,q,z,1-t,hh,dd
  if dd and s>-9999 and a+1<b:
   v=-ab(*args,-a-1,-a,l+1)
   if a<v<b:v=-ab(*args,-b,-a,l+1)
  else:v=-ab(*args,-b,-a,l+1)
  if v>s:s=v;n=m
  if v>a:a=v
  if a>=b:
   if not w:K[l]=m;H[t,m]=H.get((t,m),0)+d*d
   break
 if D<=d:T[key]=d,s+l*((s>8000)-(s<-8000)),(s>=b)-(s<=a0),n
 return s

def pick(g):
 global T,K,H,N,J,Q
 L=g['legal_moves']
 r=L[0]
 if len(L)==1:return r
 try:
  b,t,h=g['position'].split()
  t=int(t=='w');h=int(h);Q=t
  p=o=k=0
  if len(b)!=32:raise ValueError
  for s,v in zip(O,b):
   if v=='.':continue
   if v.lower()=='bw'[t]:p|=s
   else:o|=s
   if v.isupper():k|=s
  J={}
  for m in L:
   z=1
   for i in range(0,len(m),2):
    z=z*64+I[m[i:i+2]]
   J[z]=m
  T={}
  K=[0]*128
  H={}
  N=20000
  for d in range(1,65):
   a=ab(p,o,k,t,h,d,-9999,9999,0)
   r=J[T[p,o,k,t,h][3]]
   if abs(a)>8000:break
 except StopIteration:return r
 except Exception:return L[0]
 return r

def post(path,data):
 q=U.Request(URL+path,json.dumps(data).encode(),
  {'Content-Type':'application/json'})
 with U.urlopen(q) as r:return json.load(r)

if __name__=='__main__':
 URL=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
 g=post('/game',{})
 while g['status']!='done':
  L=g.get('legal_moves')
  if g['status']!='your_move' or not L:
   g=post('/game',{});continue
  m=pick(g)
  for v in [m]+[v for v in L if v!=m]:
   try:g=post('/move',{'game':g['game'],'move':v})
   except HTTPError as e:
    if e.code!=400:raise
    e.close()
   else:break
  else:g=post('/game',{})
