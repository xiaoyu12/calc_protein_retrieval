# Compare new proteins with the final set and each other
W=WORK_DIR/new; mkdir -p $W/bl; cd $W/bl; P="PROJECT_DIR"; sed 's/ .*//' "$P/calcification_proteins_final.fasta" | sed 's/^>[a-z]*|\([^|]*\)|.*/>\1/' > fin.fa; cp "$P/new.fasta" new.fa; D=ENV_DIR/bioconda/bin/diamond; $D makedb --in fin.fa -d fin --quiet; $D makedb --in new.fa -d new --quiet
F="qseqid sseqid pident length qlen slen evalue bitscore"
(timeout 100 $D blastp -q new.fa -d fin -o n2f.tsv --sensitive -k 25 -e 1e-5 -p 16 --masking 0 --quiet -f 6 $F) & (timeout 100 $D blastp -q new.fa -d new -o n2n.tsv --sensitive -k 200 -e 1e-5 -p 16 --masking 0 --quiet -f 6 $F) & wait; wc -l *.tsv; cut -f1 n2f.tsv | sort -u | wc -l
awk '$3>=95 && $4>=.9*($5<$6?$5:$6)' n2f.tsv | head -40
