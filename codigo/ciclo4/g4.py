import sys
def P(W=24,L=200,ell=0,s=0,G=0,c=0,u=0,fr=0,M=8,p0=.5,z=20,best=0,al=1,d0=1e-3,d1=.5,U=.1,rho=0,mr=0,tau=0,Lam=0): print(W,L,ell,s,G,c,u,fr,M,p0,z,best,al,d0,d1,U,rho,mr,tau,Lam)
k=sys.argv[1]
if k in("A1","A2"):
    W,L=(12,100) if k=="A1" else (24,200)
    for al in (0,1,2):
        for d0 in (1e-3,1e-4):
            for U in (.01,.03,.1,.3): P(W,L,al=al,d0=d0,U=U)
if k=="A3":
    for al,U in ((1,.03),(1,.1),(2,.03),(2,.1)): P(24,400,al=al,U=U)
if k=="B":
    for al,U in ((1,.1),(1,.3),(2,.1),(2,.3)):
        for rho in (.005,.02):
            for mr in (0,1): P(al=al,U=U,rho=rho,mr=mr)
if k=="C":
    for tau in (0,2,5,10,20):
        for rho,mr in ((0,0),(.02,0),(.02,1)):
            P(12,200,d0=.1,d1=.1,U=.04,tau=tau,rho=rho,mr=mr); P(12,200,al=1,U=.1,tau=tau,rho=rho,mr=mr)
if k=="D":
    for Lam in (5,10,20,40,80):
        for rho,mr in ((0,0),(.02,0),(.02,1)):
            P(12,200,d0=.1,d1=.1,U=.04,Lam=Lam,rho=rho,mr=mr); P(12,200,al=1,U=.1,Lam=Lam,rho=rho,mr=mr)
if k=="E":
    for U in (.03,.1):
        for rho,mr in ((0,0),(.02,0)): P(24,200,2,2,.1,.2,.8,.5,best=1,al=1,U=U,rho=rho,mr=mr)
