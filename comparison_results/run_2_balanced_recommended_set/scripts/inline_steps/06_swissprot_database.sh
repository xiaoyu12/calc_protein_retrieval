# Download Swiss-Prot and build a search database
W=WORK_DIR/new; mkdir -p $W/sp; cd $W/sp; timeout 280 curl -sSf -m 270 -o sp.fa.gz https://ftp.uniprot.org/pub/databases/uniprot/current_release/knowledgebase/complete/uniprot_sprot.fasta.gz && gzip -t sp.fa.gz && ENV_DIR/bioconda/bin/diamond makedb --in sp.fa.gz -d sp -p 8 --quiet && ls -la
