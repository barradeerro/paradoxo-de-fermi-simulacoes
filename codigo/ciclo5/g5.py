import sys
TH=(.15,.3,.5,.7,.85,1,1.15,1.3,1.5,1.75,2,2.5,3,4)
Z=(.03,.1,.3,1,2,3,5)
def P(z,th,Tl=.02,p=.5,m=1,vf=1,ex=0,nx=60,nw=12,rf=0): print(z,th,Tl,p,m,vf,ex,nx,nw,rf)
k=sys.argv[1]
for z in (Z if k in("sir","sis","sis3") else (.03,.3,1) if k!="big" else (.1,1)):
    for t in TH:
        if k=="sir": P(z,t)
        if k=="sis": P(z,t,m=0)
        if k=="sis3": P(z,t,m=0,rf=3)
        if k=="exp": P(z,t,ex=1)
        if k=="Tl2": P(z,t,Tl=.2)
        if k=="Tl1": P(z,t,Tl=1)
        if k=="p1": P(z,t,Tl=.2,p=.1)
        if k=="big": P(z,t,nx=120,nw=24)
