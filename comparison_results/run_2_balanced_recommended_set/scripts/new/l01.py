from nl import *
L={r['accession']:r for r in csv.DictReader(open('calcification_proteins_categories.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
best={}
for l in open(W+'bl/n2f.tsv'):
    q=l.split('\t')
    if q[0] not in best or float(q[7])>best[q[0]][2]: best[q[0]]=(q[1],float(q[2]),float(q[7]),int(q[3]),float(q[6]))
print('best hit label per given category')
for c in '01','02','03': print(c,Counter(L[best[a][0]]['subcategory_label'] for a in M if a in best and M[a]['category']==c))
print('--haptophyte');
for a in M:
    if M[a]['confidence']=='haptophyte_candidate': b=best.get(a); print(a,M[a]['category'],U[a]['Protein names'][:60],'|',U[a]['Organism'][:22],U[a]['Pfam'],U[a]['InterPro'][:60],U[a]['PANTHER'].replace(' ','')[:50],b and (L[b[0]]['subcategory_label'],b[1],b[2]))
print('--01 not plain')
for a in M:
    if M[a]['category']=='01' and not (pf(a)&{'PF00194','PF00955','PF00484'}): print(a,U[a]['Protein names'][:80],'|',U[a]['Organism'][:25],U[a]['Pfam'],U[a]['InterPro'][:50],U[a]['EC number'],U[a]['Length'],(best.get(a) and L[best[a][0]]['subcategory_label']))
print('--01 names'); [print(n,x) for x,n in Counter(re.split(r' \(| \[',U[a]['Protein names'])[0][:60]+' | '+(';'.join(sorted(pf(a)))) for a in M if M[a]['category']=='01').most_common(110)]
