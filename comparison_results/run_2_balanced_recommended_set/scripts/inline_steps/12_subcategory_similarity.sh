# Count subcategories and measure similarity between them
W=WORK_DIR/new; O=$W/merge; mkdir -p $O; D=ENV_DIR/bioconda/bin/diamond
head -1 02_calcium_delivery_and_proton_pH_homeostasis.tsv | tr '\t' '\n' | cat -n
$D makedb --in calcification_proteins_final.fasta -d $O/all --quiet
timeout 100 $D blastp -q calcification_proteins_final.fasta -d $O/all -o $O/self.tsv --sensitive -e 1e-5 -k 0 --threads 6 --quiet -f 6 qseqid sseqid pident length evalue bitscore qcovhsp scovhsp; wc -l $O/self.tsv
cat > $O/m.py <<'E'
import csv,glob,sys
from collections import Counter,defaultdict
R=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t'))
P=R('calcification_proteins_categories.tsv');src={}
for f in glob.glob('0[1-6]_*.tsv'):
    for r in R(f): src[r.get('accession') or r.get('Entry')]=r
hd=list(next(iter(src.values())))
pc=[h for h in hd if 'pfam' in h.lower()]; ic=[h for h in hd if 'interpro' in h.lower()]
L={x['accession']:x['subcategory_label'] for x in P}
n=Counter(L.values()); G=defaultdict(list)
for x in P: G[(x['category_name'][:2],x['subcategory_name'],x['subcategory_label'])].append(x)
print(len(P),len(G),pc,ic)
for k,v in G.items():
    d=Counter(p for x in v for p in set((src.get(x['accession'],{}).get((pc or ic or [''])[0]) or '').replace(',',';').split(';')) if p.strip())
    print(*k,len(v),'|',[(a.strip(),c) for a,c in d.most_common(4)],'|',[(a[:42],c) for a,c in Counter(x['protein_name'] for x in v).most_common(2)])
ac=lambda s:s.split('|')[1] if '|' in s else s
best=defaultdict(dict); pair=defaultdict(set)
for l in open(sys.argv[1]+'/self.tsv'):
    f=l.split('\t');a,b=ac(f[0]),ac(f[1])
    if a==b: continue
    la,lb=L[a],L[b]
    if float(f[5])>best[a].get(lb,(0,))[0]: best[a][lb]=(float(f[5]),float(f[2]),float(f[6]))
    if la!=lb and max(float(f[6]),float(f[7]))>=50: pair[(la,lb)].add(a)
print('\nCROSS: A->B  members of A with a hit (cov>=50) in B / size A ; best-hit-is-B')
top=defaultdict(int)
for a,d in best.items():
    b=max(d,key=lambda k:d[k][0])
    if b!=L[a]: top[(L[a],b)]+=1
for (x,y),s in sorted(pair.items(),key=lambda t:-len(t[1])/n[t[0][0]]):
    if len(s)/n[x]>=.2: print(x,'->',y,f'{len(s)}/{n[x]}','best',top[(x,y)])
E
ENV_DIR/pkzilla/bin/python $O/m.py $O
