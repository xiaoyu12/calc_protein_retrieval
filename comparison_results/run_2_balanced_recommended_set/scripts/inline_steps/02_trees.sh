# Build beta-adaptin and P-type ATPase trees in parallel
W=WORK_DIR; mkdir -p $W/tree; PYTHONPATH=$W ENV_DIR/pkzilla/bin/python - <<'E'
from aud import *
W='WORK_DIR/tree/'
ref=fasta('go_annotation/review_blast/reference_panel.fasta'); B={r['a']:r for r in R}
best=defaultdict(float)
for l in open('go_annotation/review_blast/set_vs_reference_panel.tsv'):
    p=l.split('\t'); c=p[1].split('|')[0]
    if c.endswith('_beta') and c[:2]=='AP': best[p[0]]=max(best[p[0]],float(p[7]))
def w(f,refsel,mem):
    seen=set(); o=open(W+f,'w'); n=0
    for k,s in ref.items():
        if refsel(k): o.write('>REF_%s\n%s\n'%(k.replace('|','_'),s)); n+=1
    for r in mem:
        if r['seq'] in seen: continue
        seen.add(r['seq']); o.write('>%s__%s\n%s\n'%(r['a'],r['s'],r['seq'])); n+=1
    print(f,n)
w('apb.fa',lambda k:k.split('|')[0] in('AP1_beta','AP2_beta','AP3_beta','AP4_beta'),[r for r in R if r['s'] in('ap4_adaptor_complex','ap1_ap2_beta_adaptin','ap_adaptor_complex_other') and best[r['a']]>=90 and r['L']>=200])
w('ptype.fa',lambda k:k.split('|')[0] in('P2A_SERCA','P2A_SPCA','P2B_PMCA','P2C_NaK','P2C_HK','P2D_Na','P3A_H_ATPase','P3B_Mg'),[r for r in R if r['s'] in('p3a_h_atpase_like','p_type_atpase_unclassified','na_k_atpase') and r['L']>=150]+[r for r in R if r['s'] in('p2a_serca_type_ca_atpase','p2b_pmca_type_ca_atpase') and r['L']>=600])
E
X=ENV_DIR/bioconda/bin; cd $W/tree
run(){ timeout 100 $X/mafft --quiet --localpair --maxiterate 100 --thread 8 $1.fa > $1.aln 2>$1.log && $X/FastTree -quiet -nopr -lg $1.aln > $1.nwk 2>>$1.log; }
run apb & run ptype & wait; ls -la; cat apb.nwk; echo; cat ptype.nwk; cd - >/dev/null
