import glob,re;p,=glob.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d+)ms',open(p).read()))),file=open('/output/'+p[7:-2]+'out','w'))