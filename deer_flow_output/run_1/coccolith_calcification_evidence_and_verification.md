# Coccolithophore calcification-related UniProt retrieval: evidence and verification

## Scope
UniProt retrievals were restricted to eight coccolithophore taxa: Emiliania huxleyi (2903), Emiliania huxleyi CCMP1516 (280463), Gephyrocapsa oceanica (38817), Coccolithus braarudii (221442), Calcidiscus leptoporus (127549), Scyphosphaera apsteinii (418940), Ochrosphaera neapolitana (35137), and Chrysotila carterae (13221).

The protein sets are heuristic candidate lists based on name/gene/keyword matching in UniProt, intended to enrich for coccolithophore biomineralization-relevant proteins rather than provide a manually curated ground-truth biomineralization proteome.

## Literature-backed rationale by category

### 1) Inorganic-carbon acquisition / carbonate chemistry
Validated UniProt candidate count: **131**. Dominant matched families were carbonic anhydrases (81), bicarbonate transporters (48), and SLC4 hits (2).
Carbonic anhydrases and bicarbonate transport systems are strong a priori candidates because coccolith formation requires controlled supply of dissolved inorganic carbon to an intracellular calcifying compartment. The 2023 joint proteomic-genomic study on *Emiliania huxleyi* explicitly positioned its candidate protein discovery effort around proteins involved in coccolithogenesis and delivered a new calcification-focused resource [citation:A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores](https://doi.org/10.1038/s41467-023-39336-1). The 2025 review on pelagic calcifying protists also emphasizes that coccolithophores calcify inside a modified cellular microenvironment, making vesicular carbonate chemistry and pH regulation central mechanistic issues [citation:Uncertain fate of pelagic calcifying protists: a cellular perspective on a changing ocean](https://doi.org/10.1093/ismejo/wraf007).

### 2) Calcium delivery and proton / pH homeostasis
Validated UniProt candidate count: **179**. Dominant matched families were sodium/calcium exchangers (98), V-type proton ATPases (74), vacuolar proton pump hits (5), calcium-transporting ATPases (2), and one HVCN1-like proton-channel hit (1).
This category is strongly supported by cell-biological logic and recent literature. The 2025 *Science Advances* study visualized dynamic calcium-rich intracellular compartments in *Chrysotila carterae*, directly supporting the existence of dedicated calcium storage/transport intermediates during coccolith biomineralization [citation:Dynamic change of calcium-rich compartments during coccolithophore biomineralization](https://doi.org/10.1126/sciadv.adv0618). The 2025 review likewise highlights maintenance of pH homeostasis in calcification compartments as a key unresolved issue [citation:Uncertain fate of pelagic calcifying protists: a cellular perspective on a changing ocean](https://doi.org/10.1093/ismejo/wraf007). Although the 2026 proton-channel paper is from sea urchin rather than coccolithophores, it provides strong cross-biomineralization support for proton channels as regulators of vesicular carbonate chemistry and therefore supports inclusion of proton-channel-like candidates as mechanistic analogs, not coccolithophore-specific evidence [citation:Proton channels govern vesicular carbonate chemistry in mineralizing cells of a marine calcifier](https://doi.org/10.1038/s41467-026-70837-x).

### 3) Organic matrix / crystal templating / adhesion
Validated UniProt candidate count: **461**. Dominant matched families were lectins (146), fibronectin-like proteins (139), MAM-domain proteins (78), glycoproteins (58), Sel1-repeat proteins (28), and Cell-adhesion keyword hits (9).
This category is directly motivated by coccolith-matrix proteomics. The 2024 coccolith-matrix paper found recurring features across coccolithophore species, including 14-3-3 domains, protease-related functions, cupredoxin domains, and especially pentapeptide-repeat proteins, which the authors propose may help control coccolith growth [citation:Exploring proteins within the coccolith matrix](https://doi.org/10.1038/s41598-024-83052-9). That study supports the broader idea that extracellular or vesicle-associated matrix proteins, repeat proteins, and adhesive/glycoprotein-like scaffolds are reasonable retrieval targets even when exact coccolith-specific names are absent from UniProt annotations [citation:Exploring proteins within the coccolith matrix](https://doi.org/10.1038/s41598-024-83052-9).

### 4) Matrix-polysaccharide biosynthesis / remodeling
Validated UniProt candidate count: **1689**. Dominant matched families were sulfotransferases (580), glycosyltransferases (509), glycoside hydrolases (287), glycosyl hydrolases (107), mannosyltransferases (94), galactosyltransferases (39), xylosyltransferases (33), glucanases (27), and carbohydrate sulfotransferases (8).
Coccolith-associated polysaccharides have long been implicated in crystal shaping, and the matrix-focused literature supports active assembly and remodeling of complex carbohydrate-rich biomineralization matrices. The 2024 coccolith-matrix proteomics study further strengthens the case that proteins associated with matrix processing and biomineral surface interactions are present in coccolith material itself [citation:Exploring proteins within the coccolith matrix](https://doi.org/10.1038/s41598-024-83052-9). Because UniProt annotation is often generic in non-model algae, this category was intentionally broad and likely captures both true coccolith-matrix enzymes and more general secretory/glycan-metabolism proteins.

### 5) Coccolith-vesicle biogenesis / trafficking / membrane remodeling
Validated UniProt candidate count: **1636**. Dominant matched families were kinesins (390), myosins (252), dyneins (232), Rab proteins (172), SNAREs (138), actins (133), ARF/ADP-ribosylation factor proteins (127 combined), coatomer (67), dynamin (58), clathrin (57), syntaxins (16), sorting nexins (6), and AP-2 complex hits (4).
The coccolith vesicle is the canonical intracellular compartment for coccolith formation, so trafficking and membrane-remodeling proteins are mechanistically central. The 2019 *E. huxleyi* calcium-manipulation transcriptome/proteome study reported enrichment of membrane components, transport functions, endoplasmic-reticulum processing, and ABC transporters under calcification-relevant conditions [citation:De novo transcriptome profile of coccolithophorid alga Emiliania huxleyi CCMP371 at different calcium concentrations with proteome analysis](https://doi.org/10.1371/journal.pone.0221938). The 2023 proteogenomic study also identified proteins implicated in diverse aspects of coccolithogenesis, supporting a broad trafficking/membrane-systems candidate search [citation:A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores](https://doi.org/10.1038/s41467-023-39336-1).

### 6) Signaling / gene-control regulators
Validated UniProt candidate count: **5449**. Dominant matched families were kinase hits (3682), protein kinases (2481), EF-hand proteins (1238), serine/threonine kinases (443), SAM-domain proteins (162), calmodulins (143), phospholipase C proteins (124), transcription-factor hits (75), and 14-3-3 proteins (25).
This is intentionally the broadest and noisiest category. It is supported by repeated literature signals that calcification state depends on signaling and gene regulation, but most retrieved proteins are likely not calcification-specific. The 2019 calcium-manipulation study found enrichment of signal-transduction functions under altered calcium regimes [citation:De novo transcriptome profile of coccolithophorid alga Emiliania huxleyi CCMP371 at different calcium concentrations with proteome analysis](https://doi.org/10.1371/journal.pone.0221938). The 2024 coccolith-matrix paper also found 14-3-3-domain proteins in coccolith-associated material across species [citation:Exploring proteins within the coccolith matrix](https://doi.org/10.1038/s41598-024-83052-9). This category should therefore be treated as a discovery set for downstream prioritization, not as a clean biomineralization core set.

### 7) Additional ion transport / mineral homeostasis
Validated UniProt candidate count: **1240**. Dominant matched families were ABC transporters (669), phosphate transporters (428), magnesium transporters (112), zinc transporters (22), copper transporters (5), sulfate transporters (2), and generic metal-transport hits (2).
Additional ion-management systems are plausible cofactors of coccolithogenesis because coccolith-forming cells must coordinate calcium delivery with broader ionic balance, phosphorus-rich calcium stores, trace-metal use, and membrane transport. The 2025 calcium-compartment imaging study found calcium-rich bodies with substantial phosphorus content in *Chrysotila carterae*, supporting the relevance of phosphate handling to calcification-associated intracellular stores [citation:Dynamic change of calcium-rich compartments during coccolithophore biomineralization](https://doi.org/10.1126/sciadv.adv0618). The 2024 coccolith-matrix study also noted cupredoxin/copper-binding features in matrix-associated proteins, suggesting some trace-metal functions may intersect with biomineralization [citation:Exploring proteins within the coccolith matrix](https://doi.org/10.1038/s41598-024-83052-9).

## Verification of combined outputs

- Combined TSV rows (excluding header): **10776**.
- Combined FASTA records: **10776**.
- Combined TSV columns: accession, id, protein_name, gene_names, organism_name, organism_id, length, annotation_score, go_process, pfam, interpro, cc_function.
- The combined TSV does **not** include an explicit category/provenance column. It is therefore suitable as a union of all retrieved accessions but not sufficient by itself to trace which category or categories caused each accession to be selected.
- The combined FASTA headers are standard UniProt FASTA headers and likewise do **not** encode retrieval category provenance.
- Category provenance is currently preserved only implicitly through the seven per-category TSV/FASTA files and the per-category term-count summaries.

## Recommended interpretation
Use the per-category files as the authoritative category-resolved deliverables. Use the combined TSV/FASTA as a nonredundant union for downstream screening, clustering, or annotation. If a category-provenance table is required, the safest next step would be to build a new combined accession-to-category mapping table from the seven category TSV files rather than infer provenance from the existing union files.

## Sources
- [A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores](https://doi.org/10.1038/s41467-023-39336-1) - Proteogenomic resource and candidate coccolithogenesis proteins in *Emiliania huxleyi*.
- [Exploring proteins within the coccolith matrix](https://doi.org/10.1038/s41598-024-83052-9) - Comparative coccolith-matrix proteomics across model coccolithophore species.
- [Dynamic change of calcium-rich compartments during coccolithophore biomineralization](https://doi.org/10.1126/sciadv.adv0618) - Imaging evidence for intracellular calcium/phosphorus-rich compartments in *Chrysotila carterae*.
- [Uncertain fate of pelagic calcifying protists: a cellular perspective on a changing ocean](https://doi.org/10.1093/ismejo/wraf007) - Review emphasizing intracellular calcification compartments and pH homeostasis.
- [De novo transcriptome profile of coccolithophorid alga Emiliania huxleyi CCMP371 at different calcium concentrations with proteome analysis](https://doi.org/10.1371/journal.pone.0221938) - Calcium-condition transcriptome/proteome study supporting transport and signaling involvement.
- [Proton channels govern vesicular carbonate chemistry in mineralizing cells of a marine calcifier](https://doi.org/10.1038/s41467-026-70837-x) - Non-coccolithophore comparative biomineralization evidence supporting proton-channel relevance to vesicular carbonate chemistry.

## Deliverable inventory
- 00_all_categories_combined.fasta
- 00_all_categories_combined.tsv
- 01_inorganic_carbon_acquisition_and_carbonate_chemistry.fasta
- 01_inorganic_carbon_acquisition_and_carbonate_chemistry.summary.json
- 01_inorganic_carbon_acquisition_and_carbonate_chemistry.tsv
- 02_calcium_delivery_and_proton_pH_homeostasis.fasta
- 02_calcium_delivery_and_proton_pH_homeostasis.summary.json
- 02_calcium_delivery_and_proton_pH_homeostasis.tsv
- 03_organic_matrix_crystal_templating_adhesion.fasta
- 03_organic_matrix_crystal_templating_adhesion.summary.json
- 03_organic_matrix_crystal_templating_adhesion.tsv
- 04_matrix_polysaccharide_biosynthesis_and_remodeling.fasta
- 04_matrix_polysaccharide_biosynthesis_and_remodeling.summary.json
- 04_matrix_polysaccharide_biosynthesis_and_remodeling.tsv
- 05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.fasta
- 05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.summary.json
- 05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.tsv
- 06_signaling_and_gene_control_regulators.fasta
- 06_signaling_and_gene_control_regulators.summary.json
- 06_signaling_and_gene_control_regulators.tsv
- 07_additional_ion_transport_and_mineral_homeostasis.fasta
- 07_additional_ion_transport_and_mineral_homeostasis.summary.json
- 07_additional_ion_transport_and_mineral_homeostasis.tsv
- summary.json