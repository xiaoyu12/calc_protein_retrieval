from nl import *
fam=defaultdict(list)
for a in M:
    if M[a]['category']=='02': fam[min([p for p in pth(a) if ':' not in p] or ['-'])].append(a)
want='PTHR42861 PTHR43294 PTHR24093 PTHR11878 PTHR10846 PTHR31503 PTHR12266 PTHR12608 PTHR11566 PTHR12825 PTHR10263 PTHR45820 PTHR10151 PTHR45630 PTHR37958 PTHR22872 PTHR31837 PTHR10336 PTHR24089 PTHR18966 PTHR18945'.split()
for k in want:
    n=Counter((re.split(r' \(EC| \[',U[a]['Protein names'])[0][:75],U[a]['Pfam'][:50]) for a in fam[k]); print('##',k,len(fam[k]))
    for (x,p),c in n.most_common(45 if k not in('PTHR18945','PTHR18966','PTHR10336') else 12): print('  ',c,x,p)
