import csv,urllib.request,urllib.parse
from collections import Counter,defaultdict
W='WORK_DIR/new/'; B=W+'before_add/'
csv.field_size_limit(10**8)
rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
def fa(t):
    d={};k=None
    for l in t.splitlines():
        if l.startswith('>'): k=l.split('|')[1]; assert k not in d; d[k]=[l]
        elif l: d[k].append(l)
    return d
old=rd(B+'calcification_proteins_categories.tsv'); of=fa(open(B+'calcification_proteins_final.fasta',encoding='utf-8').read())
assert len(old)==1602 and [r['accession'] for r in old]==list(of)
add=[r for r in rd('haptophyte_candidates.tsv') if r['calcifying_species']=='yes' and r['evidence_level']=='strong']
assert len(add)==39 and all(r['organism'].startswith('Emiliania huxleyi') for r in add) and not {r['accession'] for r in add}&set(of)
cs={r['Entry']:r['Sequence'] for r in rd(W+'hap/cand.tsv')}
u='https://rest.uniprot.org/uniprotkb/accessions?'+urllib.parse.urlencode({'accessions':','.join(r['accession'] for r in add),'format':'fasta','size':500})
nf=fa(urllib.request.urlopen(u,timeout=50).read().decode())
assert set(nf)=={r['accession'] for r in add} and all(''.join(nf[a][1:])==cs[a] for a in nf)
assert all(nf[r['accession']][0].split('|')[2].split()[0]==r['entry_name'] for r in add)
H=list(old[0]); order=[]
for r in old+sorted(add,key=lambda r:(r['category_name'],r['subcategory_name'],r['accession'])):
    k=(r['category_name'],r['subcategory_name'])
    if k not in order: order.append(k)
rows=sorted(old+add,key=lambda r:(r['category_name'],order.index((r['category_name'],r['subcategory_name'])),r['accession'])); al={**of,**nf}
assert [r for r in rows if r['accession'] in of]==old
with open('calcification_proteins_categories.tsv','w',encoding='utf-8',newline='') as f:
    f.write('\t'.join(H)+'\n'); f.writelines('\t'.join(r[h] for h in H)+'\n' for r in rows)
with open('calcification_proteins_final.fasta','w',encoding='utf-8',newline='') as f:
    for r in rows: f.write('\n'.join(al[r['accession']])+'\n')
n=rd('calcification_proteins_categories.tsv'); g=fa(open('calcification_proteins_final.fasta',encoding='utf-8').read())
assert len(n)==1641 and [r['accession'] for r in n]==list(g) and all(g[a]==al[a] for a in g) and all(len(l.split('\t'))==6 for l in open('calcification_proteins_categories.tsv',encoding='utf-8'))
m=defaultdict(set); [m[r['subcategory_label']].add((r['category_name'],r['subcategory_name'])) for r in n+rd('new_proteins_categories.tsv')]; assert all(len(v)==1 for v in m.values())
q=defaultdict(list); [q[''.join(v[1:])].append(a) for a,v in g.items()]
print(len(n),'subcats',len({r['subcategory_name'] for r in n}),Counter(r['category_name'][:2] for r in n),{c:len({r['subcategory_name'] for r in n if r['category_name'][:2]==c}) for c in ('01','02','03','04','05','06')})
print(Counter(r['subcategory_label'] for r in add)); print('identical groups',[v for v in q.values() if len(v)>1])
ns={r['subcategory_name'] for r in n}|{r['subcategory_name'] for r in rd('new_proteins_categories.tsv')}; print('union subcats',len(ns),'shared accessions with new set',len(set(g)&{r['accession'] for r in rd('new_proteins_categories.tsv')}))
ids={r['accession'] for r in add}
print('near-identical',[l.split()[:4] for l in open(W+'hap/k2k.tsv') if (lambda x:x[0]<x[1] and x[0] in ids and x[1] in ids and float(x[2])>=95 and int(x[3])>=.9*max(int(x[4]),int(x[5])))(l.split())])
