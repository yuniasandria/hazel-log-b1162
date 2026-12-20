import glob,re
f,=glob.glob('/in*/*')
open('/out'+f[3:-2]+'out','w').write('%d'%sum(map(int,re.findall('took=(\d{1,30})ms',open(f).read()))))