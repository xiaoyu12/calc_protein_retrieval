# Write and verify the final FASTA file
ls calcification_proteins*.fasta 2>/dev/null; ENV_DIR/pkzilla/bin/python - <<'E'
import csv,glob
def read(p):
    d={};k=None
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\r\n')
        if l.startswith('>'): k=l.split('|')[1]; assert k not in d; d[k]=[l]
        elif l: d[k].append(l)
    return d
src={}
for f in sorted(glob.glob('0[1-6]_*.fasta')):
    for k,v in read(f).items(): assert k not in src; src[k]=v
rows=list(csv.DictReader(open('calcification_proteins_categories.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
out='calcification_proteins_final.fasta'
with open(out,'w',encoding='utf-8',newline='') as f:
    for r in rows: f.write('\n'.join(src[r['accession']])+'\n')
new=read(out)
assert list(new)==[r['accession'] for r in rows] and all(new[k]==src[k] for k in new)
assert all(new[r['accession']][0].split('|')[2].split()[0]==r['entry_name'] for r in rows)
S=[''.join(v[1:]) for v in new.values()]
gone={l.split('\t')[0] for l in open('removed_duplicates.tsv')}
print(len(src),'source;',len(new),'written; unique seqs',len(set(S)),'; empty',sum(not s for s in S),'; min/max len',min(map(len,S)),max(map(len,S)),'; removed dups present',len(gone&set(new)),'; odd chars',set(''.join(S))-set('ACDEFGHIKLMNPQRSTVWY'))
E
grep -c '>' calcification_proteins_final.fasta; head -2 calcification_proteins_final.fasta; ls -la calcification_proteins*
