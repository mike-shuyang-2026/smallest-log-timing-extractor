import os,re
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0]
s=open(os.path.join(i,f)).read();os.makedirs(o,exist_ok=True)
open(os.path.join(o,f[:-3]+'.out'),'w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',s))))+'\n')
