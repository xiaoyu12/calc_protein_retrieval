from load import *
import sys
T=tsvs()
G={r['accession']:r for r in csv.DictReader(open('go_annotation/protein_go_annotations.tsv'),delimiter='\t')}
FA={}
for f in glob.glob('0*.fasta'):
    for h,s in fasta(f).items(): FA[h.split('|')[1]]=(h,s)
R=[]
for r in T:
    a=r['accession']; R.append(dict(a=a,c=r['category_slug'][:2],s=r['go_updated_subcategory'],n=r['protein_name'],o=r['organism'],conf=r['assignment_confidence'],b=r['assignment_basis'],ipr=set(filter(None,G[a]['interpro'].split(';'))),pf=set(filter(None,G[a]['pfam'].split(';'))),L=len(FA[a][1]),h=FA[a][0],seq=FA[a][1],go=G[a]['GO_molecular_function'],mq=r['matched_subqueries']))
