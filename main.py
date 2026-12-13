import os;j=os.listdir('/input')[0];x=open('/input/'+j).read().split()[1:];r=''
while x:
 v=int(x[0]);n=int(x[1])+1;s='#'*n+'#'.join(x[2:v+2])+'#'*n;x=x[v+2:];y=h={s.find('S')};d=s.find('E');a=0
 while y and d not in y:y={y for x in y for y in(x-1,x+n,x+1,x-n)if s[y]!='#'}-h;h|=y;a+=1
 r+=str(a if d in y else-1)+'\n'
open('/output/'+j[:-2]+'out','w').write(r)