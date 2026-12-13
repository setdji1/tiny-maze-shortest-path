from os import environ,listdir
g=environ.get
i=g('MAKEFUN_INPUT_DIR','/input')
o=g('MAKEFUN_OUTPUT_DIR','/output')
f=listdir(i)[0]
L=open(i+'/'+f).read().splitlines()
a=''
p=1
while p<len(L):
 r,c=map(int,L[p].split());p+=1
 s='#'.join(L[p:p+r]);p+=r;w=c+1
 q={s.index('S')};t=s.index('E');v=set(q);d=0
 while q and t not in v:
  q={y for x in q for y in(x-1,x+1,x-w,x+w)if 0<=y<len(s)and s[y]!='#'}-v
  v|=q;d+=1
 a+=str(d if t in v else-1)+'\n'
open(o+'/'+f[:-2]+'out','w').write(a)
