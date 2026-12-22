import csv,sys
R=lambda f:list(csv.DictReader(open(f),delimiter='\t'))
hs={x['subcategory_name'] for x in R('calcification_proteins_categories.tsv')}
L={x['accession']:x['subcategory_label'] for x in R('new_proteins_categories.tsv') if x['subcategory_name'] not in hs}
o=open(sys.argv[1]+'/q.fa','w');k=0;n=0
for l in open('new_proteins_dedup.fasta'):
    if l[0]=='>':
        a=l[1:].split()[0];a=a.split('|')[1] if '|' in a else a;k=a in L
        if k:o.write(f'>{a}|{L[a]}\n');n+=1
    elif k:o.write(l)
print('queries',n,len(L))
