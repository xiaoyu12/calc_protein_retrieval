import csv,re,sys
from collections import Counter,defaultdict
csv.field_size_limit(10**8)
R={r['Entry']:r for r in csv.DictReader(open('cand.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
def best(f):
    b={}
    for l in open(f):
        q=l.rstrip('\n').split('\t')
        if q[0] not in b: b[q[0]]=q[1:]
    return b
SP=best('c2sp.tsv'); LB=best('c2lab.tsv'); LAB={}
P='PROJECT_DIR/'
for p in (P+'calcification_proteins_categories.tsv','../before_off/new_proteins_categories.tsv'):
    for r in csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE): LAB[r['accession']]=r['subcategory_label']
if __name__=='__main__':
    print(Counter(r['Organism'][:30] for r in R.values()).most_common(25))
    print('no SP hit',sum(a not in SP for a in R),'already in sets',sum(a in LAB for a in R),Counter(LAB[a] for a in R if a in LAB))
    g=defaultdict(list)
    for a,r in R.items(): g[','.join(sorted({m.split('|')[1]+':'+m.split('|')[2] for m in r['markers'].split(',')}))].append(a)
    for k,v in sorted(g.items(),key=lambda x:-len(x[1])):
        s=Counter(re.sub(r'^\S+ ','',SP[a][-1]).split(' OS=')[0][:44] if a in SP else 'NOHIT' for a in v); l=Counter(LAB[LB[a][0]] if a in LB else '-' for a in v)
        print(len(v),k,'|| lab',dict(l.most_common(4)),'|| sp','; '.join(f'{x}({n})' for x,n in s.most_common(5)))
