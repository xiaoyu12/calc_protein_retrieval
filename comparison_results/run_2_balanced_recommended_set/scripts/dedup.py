from aud import *
rows=list(csv.DictReader(open('calcification_proteins_categories.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); assert len(rows)==2051
B={r['a']:r for r in R}; L={r['accession']:r for r in rows}
S=defaultdict(list)
for r in R: S[r['seq']].append(r['a'])
drop={}; kept2=[]
for v in S.values():
    if len(v)<2: continue
    k=[a for a in v if a.startswith('A0A0D3')]; d=[a for a in v if a.startswith('R1')]
    if len(v)==2 and len(k)==1 and len(d)==1:
        assert G[k[0]]['uniprot_status']=='active_UniProtKB' and L[k[0]]['subcategory_name']==L[d[0]]['subcategory_name']
        drop[d[0]]=k[0]
    else: kept2.append([(a,B[a]['o'],L[a]['subcategory_name']) for a in v])
print('removed',len(drop)); [print('kept cross-species',x) for x in kept2]
H=list(rows[0])
out=[r for r in rows if r['accession'] not in drop]
def w(p,h,rs):
    with open(p,'w',encoding='utf-8',newline='') as f:
        f.write('\t'.join(h)+'\n'); [f.write('\t'.join(x)+'\n') for x in rs]
w('calcification_proteins_categories.tsv',H,[[r[h] for h in H] for r in out])
w('removed_duplicates.tsv',['removed_accession','removed_protein_name','kept_accession','kept_protein_name','category_name','subcategory_name'],[[d,L[d]['protein_name'],k,L[k]['protein_name'],L[k]['category_name'],L[k]['subcategory_name']] for d,k in drop.items()])
print('final',len(out),'unique seqs',len({B[r['accession']]['seq'] for r in out}),'subcats',len({r['subcategory_name'] for r in out}))
assert len({(B[r['accession']]['seq'],B[r['accession']]['o'][:9]) for r in out})==len(out)
