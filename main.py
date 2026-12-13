from glob import*;f=glob('/input/*')[0];a,w,p=open(f).read().split(),open(f.replace('in','out'),'w'),1
while a[p:]:
 n,c=map(int,a[p:p+2]);p+=2;c+=1;g='#'.join(a[p:p+n])+'#'*c;p+=n;s,e=map(g.index,'SE');v=s={s};r=-1;d=0
 while s:
  d+=1;s={i+d for i in s for d in(1,-1,c,-c)if'#'<g[i+d]}-v;v|=s
  if e in s:r=d;break
 print(r,file=w)