from nl import *
print(len(U),set(M)-set(U),set(U)-set(M)); print(list(U.values())[0].keys())
print('seq differs from uniprot',sum(U[a]['Sequence']!=S[a] for a in M if a in U))
print('no annotation at all',sum(not ipr(a) and not pf(a) for a in U),'deleted-like',sum('deleted' in U[a]['Protein names'].lower() for a in U))
print('reviewed',Counter((U[a]['Reviewed'],M[a]['confidence']) for a in U))
for c in ('01','02','03'):
    print('=====',c); n=Counter()
    ex={}
    for a in M:
        if M[a]['category']==c: k=';'.join(sorted(pf(a))) or '-'; n[k]+=1; ex.setdefault(k,[]).append(U[a]['Protein names'][:60])
    for k,v in n.most_common(70 if c!='03' else 90): print(v,k[:70],'|',' / '.join(x for x,_ in Counter(ex[k]).most_common(3)))
    print('rest',sum(v for k,v in n.most_common()[70 if c!='03' else 90:]))
