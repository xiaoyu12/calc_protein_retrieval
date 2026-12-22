# Remove off-target proteins and recompute report figures
W=WORK_DIR; cp calcification_proteins_categories.tsv $W/before_offtarget.tsv; PYTHONPATH=$W ENV_DIR/pkzilla/bin/python - <<'E'
from aud import *
W='WORK_DIR/'
p='calcification_proteins_categories.tsv'
L=open(p,encoding='utf-8').read().splitlines(); H=L[0]; rows=[l.split('\t') for l in L[1:]]
off={'P1B-ATPase':5,'TMEM94':3,'ARC5-FZL':7,'PentaRep-lumen':7,'HCO3T-unv':4,'STXBP-unv':1}
gone=[r for r in rows if r[5] in off]; assert len(rows)==1629 and Counter(r[5] for r in gone)==off
keep=[r for r in rows if r[5] not in off]
with open(p,'w',encoding='utf-8',newline='') as f: f.write(H+'\n'); [f.write('\t'.join(r)+'\n') for r in keep]
new=[l.split('\t') for l in open(p,encoding='utf-8').read().splitlines()[1:]]
assert new==keep and all(len(r)==6 for r in new)
print('final',len(new),'subcats',len({r[4] for r in new}),'unique acc',len({r[0] for r in new}))
B={r['a']:r for r in R}; k={r[0] for r in new}
C=defaultdict(Counter); S=defaultdict(set)
for r in new: C[r[3][:2]][B[r[0]]['conf']]+=1; S[r[3][:2]].add(r[4])
for c in C: print(c,sum(C[c].values()),len(S[c]),dict(C[c]))
t=sum(C.values(),Counter()); print(t,{x:round(100*n/len(new),1) for x,n in t.items()})
print('fragments',sum('(Fragment' in B[a]['h'] for a in k),'retired',sum(G[a]['uniprot_status']!='active_UniProtKB' for a in k))
nd=set()
for l in open(W+'bl/all.tsv'):
    q=l.split('\t'); a,b=q[:2]
    if a!=b and a in k and b in k and B[a]['o'][:9]==B[b]['o'][:9] and float(q[2])>=95 and int(q[3])>=.9*max(int(q[4]),int(q[5])): nd.add((a,b))
par={}
def f(x):
    while par.setdefault(x,x)!=x: x=par[x]
    return x
for a,b in nd: par[f(a)]=f(b)
cl=Counter(f(x) for x in list(par)); print('near-dup extra',sum(n-1 for n in cl.values()))
d=[l.rstrip('\n').split('\t') for l in open('removed_duplicates.tsv')][1:]; g={r[0] for r in gone}
print('dups whose partner is now excluded',sum(x[2] in g for x in d))
ch="A0A0M3SAN3 A0A0M4J421 R1F3Q8 A0A0D3K2A1 A0A7S0LD16 A0A7S0LF77 A0A0D3JCN5 R1E347 A0A7S0Q657 A0A7S4BHP0 A0A7S0LL71 A0A7S4F3Y4 A0A7S0NYW2 A0A7S0J6Q4 A0A7S0J736 A0A0D3IW72 R1C0F8 A0A7S3RWS2 A0A7S3W584 A0A7S3X6R4 R1EE06 A0A0D3IBF8 R1EN43 A0A7S0L9Y2 A0A0D3IGH1 R1DHS6 A0A0D3JUL1".split()
print('corrected remaining',sum(a in k for a in ch),'now excluded',[a for a in ch if a in g])
E
