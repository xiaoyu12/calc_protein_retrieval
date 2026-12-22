# Inspect the proteins in small and overlapping subcategories
W=WORK_DIR/new; O=$W/merge; D=ENV_DIR/bioconda/bin/diamond
ls go_annotation 2>/dev/null | head; 
cat > $O/d.py <<'E'
import csv,glob,sys
from collections import Counter,defaultdict
O=sys.argv[1]
R=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t'))
P=R('calcification_proteins_categories.tsv');src={}
for f in glob.glob('0[1-6]_*.tsv'):
    for r in R(f): src[r['accession']]=r
S=set('dCA CaCA-uncl NKA HV1 V-ATPase P3A-ATPase P-ATPase-uncl NCX GH-other GT-other SulfoT N-glycan-proc N-glyc-GT O-glyc-GT AP-other AP1-2-beta GPA CSAP CDPK CaM-sig NPC SAM-TIR Actin LTL gCA Lectin-other CaBP CaT-other GT8 TPC'.split())
seq={};k=None
for l in open('calcification_proteins_final.fasta'):
    if l[0]=='>':k=l.split('|')[1];seq[k]=''
    else:seq[k]+=l
T=[x for x in P if x['subcategory_label'] in S]
open(O+'/s.fa','w').write(''.join(f">{x['accession']}\n{seq[x['accession']]}" for x in T)); print(len(T))
E
PY=ENV_DIR/pkzilla/bin/python; $PY $O/d.py $O
time timeout 110 $D blastp -q $O/s.fa -d $W/sp/sp -o $O/s.tsv --sensitive -e 1e-5 -k 1 --threads 6 --quiet -f 6 qseqid pident length evalue stitle
cat > $O/e.py <<'E'
import csv,glob,sys,re
from collections import defaultdict
O=sys.argv[1];R=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t'))
src={r['accession']:r for f in glob.glob('0[1-6]_*.tsv') for r in R(f)}
h={}
for l in open(O+'/s.tsv'):
    f=l.rstrip('\n').split('\t');h.setdefault(f[0],f"{re.sub(r'^\S+ ','',f[4]).split(' OS=')[0][:50]} {f[1]}%/{f[2]}")
ids=[l[1:].strip() for l in open(O+'/s.fa') if l[0]=='>'];g=defaultdict(list)
lab={x['accession']:x['subcategory_label'] for x in R('calcification_proteins_categories.tsv')}
for a in ids:g[lab[a]].append(a)
for k,v in g.items():
    print('##',k,len(v))
    for a in v:
        r=src.get(a,{});print('  ',a,r.get('organism','')[:18],'|',(r.get('protein_name')or'')[:38],'|',(r.get('assignment_basis')or'')[:60],'|',h.get(a,'-'))
E
$PY $O/e.py $O
