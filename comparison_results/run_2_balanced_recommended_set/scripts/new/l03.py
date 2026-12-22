from nl import *
A=[a for a in M if M[a]['category']=='03']
norm=lambda a:re.sub(r'(,? ?isoform.*|[- ]?\d+[A-Za-z]?$| variant.*)','',re.split(r' \(| \[',U[a]['Protein names'])[0])[:55]
g=defaultdict(list)
for a in A: g[(norm(a),';'.join(sorted(pf(a))) or '-')].append(a)
for k,v in sorted(g.items(),key=lambda x:(-len(x[1]),x[0])): print(len(v),k[0],'|',k[1],'|',';'.join(sorted({p for a in v for p in pth(a) if ':' not in p})[:3]),'|',','.join(v[:2]),'|',';'.join(x[:18] for x,_ in Counter(U[a]['Organism'] for a in v).most_common(3)))
