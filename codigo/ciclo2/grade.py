import sys
W,M=sys.argv[1],sys.argv[2]; full=len(sys.argv)<4
for ell in ((0,.5,1,2,4,8) if full else (2,4,8)):
  for s in (.5,1,2,4,8):
    for comp in ((0,1,2) if full else (0,)):
      for c in ((0,.1,.2,.3,.5) if comp<2 else (0,)):
        if not full and c==0: continue
        print(W,ell,s,c,.8,M,.5,comp,0,0,10,40,0,.5)
