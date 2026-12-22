from nl import *
g=defaultdict(list)
for a in S: g[S[a]].append(a)
o=lambda a:U[a]['Organism (ID)']
same=cross=0; ex=0
for v in g.values():
    if len(v)>1:
        sp=Counter(o(a) for a in v); ex+=sum(n-1 for n in sp.values())
        print(len(v),'SAME' if len(sp)==1 else 'CROSS',[(a,U[a]['Reviewed'][:3],M[a]['category'],U[a]['Protein names'][:38],U[a]['Organism'][:22]) for a in v])
print('same-species extras',ex)
by=defaultdict(list)
for a in S: by[o(a)].append(a)
sub=[(a,b) for v in by.values() for a in v for b in v if a!=b and len(S[a])<len(S[b]) and S[a] in S[b]]
print('contained same species',len({a for a,_ in sub}))
for a,b in sub[:60]: print(a,len(S[a]),'in',b,len(S[b]),U[a]['Protein names'][:40],'|',U[b]['Protein names'][:40],'|',U[a]['Organism'][:25],U[a]['Fragment'],U[a]['Reviewed'][:3])
