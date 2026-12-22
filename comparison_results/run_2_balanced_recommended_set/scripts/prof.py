import csv,re
from collections import Counter,defaultdict
R=list(csv.DictReader(open('new.csv')))
S={}
for l in open('new.fasta'):
    l=l.strip()
    if l.startswith('>'): k=l[1:]; assert k not in S,k; S[k]=''
    else: S[k]+=l
print(len(R),len(S),len({r['protein_id'] for r in R}), {r['protein_id'] for r in R}^set(S))
for c in ['category','confidence','weight','fold']: print(c,Counter(r[c] for r in R))
print(Counter(r['how'].split(' of ')[0] for r in R)); print(len({r['group'] for r in R}),'groups')
print(Counter(r['organism'] for r in R).most_common(60)); print(len({r['organism'] for r in R}))
print(Counter(re.sub(r'[A-Z]','A',re.sub(r'\d','9',r['protein_id'])) if '|' not in r['protein_id'] else 'jgi' for r in R).most_common(15))
print(Counter((r['confidence'],r['category']) for r in R))
print('unique seq',len(set(S.values())),'len',min(map(len,S.values())),max(map(len,S.values())),'odd',set(''.join(S.values()))-set('ACDEFGHIKLMNPQRSTVWY'))
F={l.split('|')[1] for l in open('calcification_proteins_final.fasta') if l[0]=='>'}
A={}
import glob
for f in sorted(glob.glob('0*.fasta')):
    for l in open(f):
        if l[0]=='>': k=l.split('|')[1]; A[k]=['',f[:2]]
        else: A[k][0]+=l.strip()
ids=set(S); print('in final by id',len(ids&F),'in 2051',len(ids&set(A)))
fs={A[k][0] for k in F}; print('identical seq to final',sum(s in fs for s in S.values()),'to 2051',sum(s in {v[0] for v in A.values()} for s in S.values()))
ex={l.split('|')[1] for l in open('excluded_offtarget_proteins.fasta') if l[0]=='>'}; print('in excluded',len(ids&ex))
print(Counter((A[r['protein_id']][1],r['category']) for r in R if r['protein_id'] in A))
