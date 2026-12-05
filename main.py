import json,os,re
W=re.compile(r'[^\W_]+')
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}
V=['tell me more about it','i am here for you','let us talk it through']
def w(s):return W.findall(s)
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(x for x in os.listdir(i)if x.endswith('.in'))[0]
c=json.load(open(os.path.join(i,f),encoding='utf-8'))
u=[h[6:]for h in c['history']if h.startswith('user: ')]
m=set(x.lower()for x in w(c['message'])if len(x)>2)
b=[l for l in u if any(len(x)>2 and x.lower()in m for x in w(l))]
r=[]
for l in b:
 for x in n(l):
  if x not in r:r.append(x)
p=f"Oh {c['name']}, {M[c['mood']]}, {V[(len(c['message'])+len(c['history']))%3]}"
if r:p+=', and I remember '+' '.join(r)
L=[h[11:]for h in c['history']if h.startswith('companion: ')]
if L and[x.lower()for x in w(p)]==[x.lower()for x in w(L[-1])]:p+=' once more'
open(os.path.join(o,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':p+'.','remember':['noted '+x for x in dict.fromkeys(n(c['message']))]})+'\n')
