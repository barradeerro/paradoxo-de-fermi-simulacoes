import sys
def P(z,th,la=0,d=1,rp=0,rr=1,so=1,Tl=.02,p=.5,m=1,vf=1,ex=0,nx=60,nw=12,rf=0): print(z,th,Tl,p,m,vf,ex,nx,nw,rf,la,d,rp,rr,so)
k=sys.argv[1]
LA=(.05,.1,.2,.3,.4,.6,.8,1,1.3)
if k=="tot":   # perda total, vida longa: longevidade compensa?
    for z in (.1,.3):
        for th in (3,10,30):
            for la in LA: P(z,th,la,1)
if k=="totsis":
    for z in (.1,.3):
        for th in (3,30):
            for la in LA: P(z,th,la,1,m=0,rf=1)
if k=="parc":  # longo prazo, recolonizavel com descanso de 1 vida
    for z in (.1,.3):
        for Tl in (.02,.5):
            for d in (.1,.5):
                for la in (.03,.1,.3): P(z,3,la,d,m=0,rf=1,so=0,Tl=Tl,nx=30)
if k=="rep":
    for z in (.1,.3):
        for d in (.1,.5):
            for rp in (1,2,3):
                for rr in (.3,1): P(z,3,.3,d,rp,rr,m=0,rf=1,so=0,nx=30)
if k=="tot3":
    for z in (.1,.3):
        for rp in (1,2,3):
            for la in (.3,.6,1,1.5): P(z,10,la,1,rp,1)
