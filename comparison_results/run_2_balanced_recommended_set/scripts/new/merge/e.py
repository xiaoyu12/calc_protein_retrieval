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
