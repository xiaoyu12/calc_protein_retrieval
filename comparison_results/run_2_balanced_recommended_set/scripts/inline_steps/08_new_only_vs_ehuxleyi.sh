# Compare the 754 proteins with all E. huxleyi UniProt proteins
W=WORK_DIR/new; O=$W/only; mkdir -p $O; D=ENV_DIR/bioconda/bin/diamond; PY=ENV_DIR/pkzilla/bin/python
cat > $O/q.py <<'E'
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
E
$PY $O/q.py $O
[ -s $O/ehux.fa ] || curl -s -m 100 --compressed "https://rest.uniprot.org/uniprotkb/stream?query=(taxonomy_id:2903)&format=fasta&compressed=false" -o $O/ehux.fa
grep -c '>' $O/ehux.fa; tail -c 100 $O/ehux.fa | tail -1
$D makedb --in $O/ehux.fa -d $O/ehux --quiet
$D blastp -q $O/q.fa -d $O/ehux -o $O/hit.tsv --very-sensitive -e 1e-5 -k 5 --threads 6 --quiet -f 6 qseqid sseqid pident length evalue bitscore qcovhsp scovhsp stitle
ls $W/sp; wc -l $O/hit.tsv
