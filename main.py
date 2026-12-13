import os
e=os.getenv
I,O=[e('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
f=os.listdir(I)[0]
L=open(I+'/'+f)
o=open(O+'/'+f[:-2]+'out','w')
for _ in' '*int(next(L)):
 R,C=map(int,next(L).split());u=C+2
 g='#'*u+'#'.join(next(L)for _ in' '*R)+'#'*u
 S,E=map(g.find,'SE');v=q={S};d=0
 while q and E not in v:
  d+=1;q={y for x in q for y in(x-1,x+1,x-u,x+u)if g[y]>'#'}-v;v|=q
 print(d*(E in v)or-1,file=o)