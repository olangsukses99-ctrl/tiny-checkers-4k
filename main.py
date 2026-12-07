import os,json,urllib.request as R
D=((-1,-1),(-1,1),(1,-1),(1,1))
I=10 ** 9
def J(b,i,p):
 r,c=divmod(i,8); o=[]
 for dr,dc in (D if abs(p) == 2 else D[2:] if p < 0 else D[:2]):
  r1,c1,r2,c2=r + dr,c + dc,r + 2 * dr,c + 2 * dc
  if 0 <= r2 < 8 and 0 <= c2 < 8:
   m=b[r1 * 8 + c1]
   if m and (m > 0) != (p > 0) and not b[r2 * 8 + c2]:
    n=b[:]; n[i]=0; n[r1 * 8 + c1]=0; j=r2 * 8 + c2
    if abs(p) == 1 and r2 in (0,7):
     n[j]=2 * p; o.append((i,j))
    else:
     n[j]=p; s=J(n,j,p)
     o += [(i,) + t for t in s] if s else [(i,j)]
 return o
def G(b,s):
 cp,q=[],[]
 for i,p in enumerate(b):
  if not p or (p > 0) != (s > 0):
   continue
  cp += J(b,i,p); r,c=divmod(i,8)
  ds=D if abs(p) == 2 else ((-1,-1),(-1,1)) if s > 0 else ((1,-1),(1,1))
  for dr,dc in ds:
   r1,c1=r + dr,c + dc
   if 0 <= r1 < 8 and 0 <= c1 < 8 and not b[r1 * 8 + c1]:
    q.append((i,r1 * 8 + c1))
 return (cp,1) if cp else (q,0)
def A(b,mv):
 n=b[:]; p=n[mv[0]]; n[mv[0]]=0
 for a,z in zip(mv,mv[1:]):
  ra,ca=divmod(a,8); rz,cz=divmod(z,8)
  if abs(rz - ra) == 2:
   n[((ra + rz) // 2) * 8 + (ca + cz) // 2]=0
 if abs(p) == 1 and mv[-1] // 8 in (0,7):
  p=2 * p
 n[mv[-1]]=p
 return n
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if not p:
   continue
  r,c=divmod(i,8); mid=2 <= r <= 5 and 2 <= c <= 5
  if abs(p) == 2:
   v=310 + (6 if mid else 0)
  else:
   adv=(7 - r) if p > 0 else r; home=(r == 7) if p > 0 else (r == 0)
   v=100 + 7 * adv + (5 if mid else 0) + (7 if home else 0) + (9 if adv == 6 else 0)
  t += v if p > 0 else -v
 return t * s
N=[0]
def S(b,s,d,al,be,ply):
 N[0] += 1
 ms,caps=G(b,s)
 if not ms:
  return -100000 + ply
 if d == 0:
  if caps and N[0] < 24000:
   d=1
  else:
   return E(b,s)
 if N[0] > 26000:
  return E(b,s)
 def k(mv):
  a,z=mv[0],mv[-1]; ra,ca=divmod(a,8); rz,cz=divmod(z,8)
  return abs(b[((ra + rz) // 2) * 8 + (ca + cz) // 2]) if abs(rz - ra) == 2 else 0
 ms.sort(key=k,reverse=True)
 best=-I
 for mv in ms:
  sc=-S(A(b,mv),-s,d - 1,-be,-al,ply + 1)
  if sc > best:
   best=sc
  if best > al:
   al=best
  if al >= be:
   break
 return best
def B(b,s,d=6):
 N[0]=0
 ms,_=G(b,s)
 if not ms:
  return None
 if len(ms) == 1:
  return ms[0]
 def k(mv):
  a,z=mv[0],mv[-1]
  return abs(b[((a // 8 + z // 8) // 2) * 8 + (a % 8 + z % 8) // 2]) if abs(z // 8 - a // 8) == 2 else 0
 ms.sort(key=k,reverse=True)
 best,bm,al=-I,ms[0],-I
 for mv in ms:
  sc=-S(A(b,mv),-s,d - 1,-I,-al,1)
  if sc > best:
   best,bm=sc,mv
  if sc > al:
   al=sc
 return bm
U=os.environ.get("MAKEFUN_ENV_URL","").rstrip("/")
def C(p,d):
 q=R.Request(U + p,data=json.dumps(d).encode(),headers={"Content-Type": "application/json"})
 with R.urlopen(q,timeout=30) as x:
  return json.load(x)
def NM(i):
 return chr(97 + i % 8) + str(i // 8 + 1)
def P(f):
 mp={"b": -1,"B": -2,"w": 1,"W": 2}; b=[0] * 64
 for n,ch in enumerate(f[0]):
  if ch != ".":
   r=n // 4; b[r * 8 + (n % 4) * 2 + r % 2]=mp[ch]
 return b,-1 if f[1] == "b" else 1
def play():
 while U:
  g=C("/game",{})
  if g.get("status") == "done":
   return
  while g.get("status") == "your_move":
   b,s=P(g["position"].split()); bm=B(b,s); mv="".join(NM(i) for i in bm) if bm else None
   if mv not in g["legal_moves"]:
    cs=[m for m in G(b,s)[0] if "".join(NM(i) for i in m) in g["legal_moves"]]
    mv="".join(NM(i) for i in max(cs,key=lambda m: E(A(b,m),s))) if cs else g["legal_moves"][0]
   g=C("/move",{"game": g["game"],"move": mv})
if __name__ == "__main__":
 play()
