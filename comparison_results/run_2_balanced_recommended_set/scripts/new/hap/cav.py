import csv,re
from collections import defaultdict
from look import R,P
c=[r for r in csv.DictReader(open(P+'haptophyte_candidates.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)]
T=defaultdict(list)
for l in open('c2sp.tsv'): q=l.rstrip('\n').split('\t'); T[q[0]].append((float(q[7]),int(q[3]),re.sub(r'^\S+ ','',q[8]).split(' OS=')[0][:48]))
for r in c:
    if r['subcategory_label']=='CaV-alpha1': a=r['accession']; print(a,r['evidence_level'],R[a]['Length'],r['organism'][:14],R[a]['Pfam'],'|',[x for x in T[a][:5]])
