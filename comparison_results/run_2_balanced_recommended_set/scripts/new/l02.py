from nl import *
g=defaultdict(list)
for a in M:
    if M[a]['category']=='02': g[min([p for p in pth(a) if ':' not in p] or ['-'])].append(a)
print(len(g))
for k,v in sorted(g.items(),key=lambda x:-len(x[1])):
    if k=='-': continue
    n=Counter(re.split(r' \(| \[',U[a]['Protein names'])[0][:48] for a in v)
    print(len(v),k,'|'.join(x for x,_ in n.most_common(4)))
print('NO PANTHER'); [print(a,U[a]['Protein names'][:90],'|',U[a]['Organism'][:25],'|',U[a]['Pfam'],U[a]['Length']) for a in g['-']]
