# Coccolithophore calcification proteins from UniProt

This folder contains category-structured UniProt downloads for calcification-associated proteins from the following coccolithophore scope: Emiliania huxleyi, Emiliania huxleyi CCMP1516, Gephyrocapsa oceanica, Coccolithus braarudii, Calcidiscus leptoporus, Scyphosphaera apsteinii, Ochrosphaera neapolitana, and Chrysotila carterae.

## Files
- `01_*.fasta` to `07_*.fasta`: category-specific FASTA downloads
- `01_*.tsv` to `07_*.tsv`: category-specific metadata tables with retrieval query and matched evidence terms
- `combined_deduplicated_all_categories.fasta`: union of all category FASTA files, deduplicated by accession
- `combined_deduplicated_all_categories.tsv`: deduplicated metadata table with aggregated categories
- `references_and_evidence.md` and `.tsv`: literature rationale and evidence supporting the category design
- `summary.json`: retrieval metadata, counts, and per-category species breakdowns

## Notes
- Retrieval is intentionally broad within literature-motivated families to favor exhaustive downstream curation.
- FASTA files are category specific; overlapping proteins can appear in more than one category.
- Most UniProt entries in this taxonomic scope are TrEMBL annotations, so downstream filtering is recommended for high-confidence analyses.
