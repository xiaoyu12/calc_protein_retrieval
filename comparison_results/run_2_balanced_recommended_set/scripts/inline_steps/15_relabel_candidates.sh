# Relabel the 38 CaM-sig rows in the candidates list
B=WORK_DIR/new/before_merge
ENV_DIR/pkzilla/bin/python - $B <<'E'
import sys
f='haptophyte_candidates.tsv';o=open(sys.argv[1]+'/'+f,newline='').read()
a='\tca_calmodulin_kinase_and_phosphatase\tCaM-sig\t';b='\tca_dependent_kinase_and_phosphatase\tCaK-PP\t'
assert open(f,newline='').read()==o and o.count(a)==38
n=o.replace(a,b);open(f,'w',newline='').write(n)
r=open(f,newline='').read();assert r.replace(b,a)==o and 'CaM-sig' not in r;print(r.count(b),len(r.splitlines())-1)
for x in('CDPK','CaCA-uncl','N-glyc-GT','N-glycan-proc'):assert x not in r
E
