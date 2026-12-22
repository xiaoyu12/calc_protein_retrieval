# Run all-vs-all BLASTP and report discordant subcategory assignments
W=WORK_DIR; P=ENV_DIR/pkzilla/bin/python
mkdir -p $W/bl; sed -E 's/^>[a-z]+\|([^|]+)\|.*/>\1/' 0*.fasta excluded_offtarget_proteins.fasta > $W/bl/all.fa; grep -c '>' $W/bl/all.fa
cd $W/bl && makeblastdb -in all.fa -dbtype prot -out all >/dev/null && time blastp -query all.fa -db all -evalue 1e-5 -max_target_seqs 500 -num_threads 12 -outfmt "6 qseqid sseqid pident length qlen slen evalue bitscore qstart qend sstart send" > all.tsv; wc -l all.tsv; cd - >/dev/null
PYTHONPATH=$W $P - <<'E'
from aud import *
print(Counter(r['o'] for r in R).most_common(40))
B={r['a']:r for r in R}
q=defaultdict(dict)
for l in open('WORK_DIR/bl/all.tsv'):
    p=l.rstrip().split('\t')
    if p[0]!=p[1] and p[0] in B and p[1] in B:
        x=(float(p[7]),float(p[2]),int(p[3]),int(p[4]),int(p[5]))
        if p[1] not in q[p[0]] or q[p[0]][p[1]][0]<x[0]: q[p[0]][p[1]]=x
# identical-seq
S=defaultdict(list)
for r in R: S[r['seq']].append(r)
print('identical groups',sum(len(v)>1 for v in S.values()),'redundant',sum(len(v)-1 for v in S.values()), 'discordant',[[(x['a'],x['s']) for x in v] for v in S.values() if len({x['s'] for x in v})>1])
print("--- near-identical (>=90% id, >=80% of shorter, >=50aa) discordant")
seen=set()
for a in q:
    for b,x in q[a].items():
        if x[1]>=90 and x[2]>=50 and x[2]>=.8*min(x[3],x[4]) and B[a]['s']!=B[b]['s'] and (b,a) not in seen:
            seen.add((a,b)); print(a,B[a]['c'],B[a]['s'],B[a]['L'],B[a]['n'][:50],'|',b,B[b]['c'],B[b]['s'],B[b]['L'],B[b]['n'][:50],x)
print("--- best hits mostly other subcategory")
for a in q:
    h=sorted(q[a].items(),key=lambda t:-t[1][0])[:7]
    own=max([x[0] for b,x in q[a].items() if B[b]['s']==B[a]['s']],default=0)
    ob,ox=max(((b,x) for b,x in q[a].items() if B[b]['s']!=B[a]['s']),key=lambda t:t[1][0],default=(None,(0,)))
    if ob and ox[0]>1.3*own and ox[0]>60: print(B[a]['c'],B[a]['s'],a,B[a]['L'],B[a]['n'][:55],B[a]['conf'],'own',own,'| best other',ob,B[ob]['c'],B[ob]['s'],ox)
E
