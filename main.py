import os
i,=os.listdir('/input');a=open('/input/'+i).read().split();p=1;o=[]
for _ in[0]*int(a[0]):
 r,c=map(int,a[p:p+2]);g='#'*(c+3)+'##'.join(a[p+2:p+r+2])+'#'*(c+3);p+=r+2;c+=2;q=[g.find('S')];d=[-1]*len(g);d[q[0]]=0
 for x in q:
  for y in x-1,x+1,x-c,x+c:
   if g[y]!='#'and d[y]<0:d[y]=d[x]+1;q+=y,
 o+=d[g.find('E')],
open('/output/'+i[:-2]+'out','w').write('\n'.join(map(str,o))+'\n')
