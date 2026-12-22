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
