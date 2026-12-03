import glob,json,os,re,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
def S(c):
 n,m,h,g=c.values()
 u=[x[6:]for x in h if x[:6]=='user: ']
 k=[x[11:]for x in h if x[:11]=='companion: ']
 d={w.lower()for w in W(g)if len(w)>2}
 r=list(dict.fromkeys(y for x in u if any(len(w)>2 and w.lower()in d for w in W(x))for y in N(x)))
 t=f'Oh {n}, {M[m]}! Tell me more.'
 if r:t+=f' I remember {", ".join(r)}.'
 if k and[w.lower()for w in W(t)]==[w.lower()for w in W(k[-1])]:t+=' again'
 return{'reply':t,'remember':['mentioned '+y for y in dict.fromkeys(N(g))]}
f=glob.glob('/input/*.in')
if f:
 os.makedirs('/output',exist_ok=1)
 for p in f:open('/output/'+p[7:-3]+'.out','w').write(json.dumps(S(json.load(open(p,'rb'))))+'\n')
else:sys.stdout.write(json.dumps(S(json.load(sys.stdin.buffer)))+'\n')
