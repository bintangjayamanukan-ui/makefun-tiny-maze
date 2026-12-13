import os
p='/input/';f=os.listdir(p)[0];t=open(p+f).read().split();i=1;o=[]
while i<len(t):
 r,c=map(int,t[i:i+2]);i+=2;g=t[i:i+r];i+=r
 j='#'.join(g);w={k for k,ch in enumerate(j)if ch!='#'}
 s=j.index('S');e=j.index('E');q={s};v={s};d=0
 while q and e not in q:
  q=({z+n for z in q for n in(1,-1,c+1,-c-1)}&w)-v;v|=q;d+=1
 o+=d if e in q else-1,
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))
