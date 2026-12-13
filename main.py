import os
e=os.getenv
I=e('MAKEFUN_INPUT_DIR');O=e('MAKEFUN_OUTPUT_DIR');f=os.listdir(I)[0];L=open(I+'/'+f);o=open(O+'/'+f[:-2]+'out','w')
for _ in' '*int(next(L)):
 R,C=map(int,next(L).split());u=C+2
 g='#'*u+'#'.join(next(L)for _ in' '*R)+'#'*u
 S,E=map(g.find,'SE');v=q={S};d=0
 while E not in v and q:
  d+=1;q={y for x in q for y in(x-1,x+1,x-u,x+u)if g[y]>'#'}-v;v|=q
 print(d*(E in v)or-1,file=o)