import json,os,re
W=re.compile(r'\w+').findall
f=os.listdir('/input')[0]
n,m,h,s=json.load(open('/input/'+f,'rb')).values()
w='yay hug nap calm vent hype alone game'.split()['hap sad tir anx ang exc lon bor'.split().index(m[:3])]
u=[x[6:]for x in h if x[0]=='u']
p=[x[11:]for x in h if x[0]=='c']
g={y.lower()for y in W(s)if y[2:]}
N=lambda t:[y for y in W(t)if y[0].isupper()]
r=[y for x in u if g&{y.lower()for y in W(x)if y[2:]}for y in N(x)]
R=f"{n}, {w}!"+(f" {', '.join(r)}."if r else"")
if p and W(R.lower())==W(p[-1].lower()):R+=' again'
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':R,'remember':N(s)})+'\n')
