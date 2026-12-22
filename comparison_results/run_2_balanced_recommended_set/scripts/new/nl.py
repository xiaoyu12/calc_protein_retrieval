import csv,glob,re
from collections import Counter,defaultdict
csv.field_size_limit(10**8)
W='WORK_DIR/new/'
M={r['protein_id']:r for r in csv.DictReader(open('new.csv'))}
U={}
for f in sorted(glob.glob(W+'up/*.tsv')):
    for r in csv.DictReader(open(f),delimiter='\t',quoting=csv.QUOTE_NONE): U[r['Entry']]=r
S={}
for l in open('new.fasta'):
    l=l.strip()
    if l.startswith('>'): k=l[1:]; S[k]=''
    else: S[k]+=l
def ipr(a): return set(filter(None,U[a]['InterPro'].split(';')))
def pf(a): return set(filter(None,U[a]['Pfam'].split(';')))
def pth(a): return set(filter(None,U[a]['PANTHER'].split(';')))
