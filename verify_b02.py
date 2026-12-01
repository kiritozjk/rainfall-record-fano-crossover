from fractions import Fraction as F
from itertools import product
import math

def exact(n,p,u,v):
    h=[F(0)]; h2=[F(0)]
    for k in range(1,n+1):
        h.append(h[-1]+F(1,k)); h2.append(h2[-1]+F(1,k*k))
    d={(0,0):1-p,(1,1):p}
    for _ in range(n-1):
        nd={}
        for (s,k),w in d.items():
            for j,t in [(0,1-u if s==0 else v),(1,u if s==0 else 1-v)]:
                nd[j,k+j]=nd.get((j,k+j),F(0))+w*t
        d=nd
    mass=[sum(w for (s,j),w in d.items() if j==k) for k in range(n+1)]
    direct=[F(0)]*(n+1)
    for path in product((0,1),repeat=n):
        w=p if path[0] else 1-p
        for s,t in zip(path,path[1:]): w*=((1-u,u),(v,1-v))[s][t]
        direct[sum(path)]+=w
    assert mass==direct and sum(mass)==1
    q=mass[0]; mu=sum(w*h[k] for k,w in enumerate(mass))
    second=sum(w*(h[k]**2+h[k]-h2[k]) for k,w in enumerate(mass))
    var=second-mu**2; mp=mu/(1-q); vp=second/(1-q)-mp**2
    assert var/mu==vp/mp+q*mp and q==(1-p)*(1-u)**(n-1)
    for m in range(1,n): assert sum(mass[1:m+1])<=m*(u+v)
    return q,mu,var/mu,vp/mp

for name,u,v in [('iid',F(3,10),F(7,10)),('persistent',F(3,70),F(1,10))]:
    vals=exact(14,F(3,10),u,v)
    print(name,*(f'{float(x):.8f}' for x in vals))
for n in [14,100,1000]:
    p=F(3,10); q=F(1,5); beta=(1-q-p)/(1-F(1,n)); alpha=p-beta/n
    assert min(alpha,beta,q)>=0 and alpha+beta+q==1 and alpha+beta/n==p
    h=sum(F(1,k) for k in range(1,n+1)); h2=sum(F(1,k*k) for k in range(1,n+1))
    mu=alpha*h+beta; var=alpha*(h*h+h-h2)+beta-mu*mu
    print('mixture',n,'F/log(n)',float(var/mu)/math.log(n))
print('PASS')
