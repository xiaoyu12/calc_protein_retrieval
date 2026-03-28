# Coccolithophore Calcification Protein Retrieval

## UniProt retrieval strategy

Proteins were downloaded from UniProtKB with six literature-backed functional categories.
Each category was expanded into several keyword/domain subqueries and restricted to coccolithophore taxa by organism-name clauses.
The taxon clause included exact model species names and broader coccolithophore genera to improve recall while keeping the search confined to coccolithophores.

Category membership is query-based rather than experimentally validated for every accession.
Interpret the evidence tiers as follows:

- `direct`: explicitly supported in coccolithophore calcification studies.
- `strong`: proteomic, transcriptomic, or domain-based support tied to coccolithogenesis.
- `inferential`: plausible matrix/regulatory candidates included for exhaustiveness.

Overlaps between category FASTA files are expected because some proteins match multiple literature-backed subqueries.

## Included Taxon Clause

`(organism_name:"Emiliania huxleyi" OR organism_name:"Gephyrocapsa huxleyi" OR organism_name:"Gephyrocapsa oceanica" OR organism_name:"Coccolithus braarudii" OR organism_name:"Coccolithus pelagicus" OR organism_name:"Calcidiscus leptoporus" OR organism_name:"Pleurochrysis carterae" OR organism_name:"Ochrosphaera neapolitana" OR organism_name:"Scyphosphaera apsteinii" OR organism_name:Pleurochrysis OR organism_name:Gephyrocapsa OR organism_name:Coccolithus OR organism_name:Calcidiscus OR organism_name:Scyphosphaera OR organism_name:Ochrosphaera OR organism_name:Helicosphaera OR organism_name:Syracosphaera OR organism_name:Braarudosphaera OR organism_name:Reticulofenestra OR organism_name:Umbilicosphaera OR organism_name:Umbellosphaera OR organism_name:Pontosphaera OR organism_name:Rhabdosphaera OR organism_name:Florisphaera OR organism_name:Alisphaera OR organism_name:Calyptrosphaera OR organism_name:Coronosphaera OR organism_name:Acanthoica OR organism_name:Michaelsarsia OR organism_name:Cruciplacolithus OR organism_name:Gladiolithus OR organism_name:Chrysotila OR organism_name:Hymenomonas)`

## Retrieved Accessions by Category

- 01_inorganic_carbon_acquisition_and_carbonate_chemistry: 140 accessions
- 02_calcium_delivery_and_proton_pH_homeostasis: 205 accessions
- 03_organic_matrix_crystal_templating_and_adhesion: 292 accessions
- 04_matrix_polysaccharide_biosynthesis_and_remodeling: 290 accessions
- 05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling: 594 accessions
- 06_signaling_and_gene_control_regulators: 597 accessions

## Observed Coccolithophore Taxa

- Calcidiscus leptoporus: 224 matched category rows
- Chrysotila carterae (Marine alga) (Syracosphaera carterae): 339 matched category rows
- Chrysotila haptonemofera (Unicellular marine alga) (Pleurochrysis haptonemofera): 6 matched category rows
- Coccolithus braarudii: 267 matched category rows
- Emiliania huxleyi (Coccolithophore) (Pontosphaera huxleyi): 769 matched category rows
- Emiliania huxleyi (strain CCMP1516): 499 matched category rows
- Gephyrocapsa oceanica: 14 matched category rows

## Primary References

- Skeffington A, Fischer A, Sviben S, et al. (2023). A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores. Nature Communications 14:3749. DOI: 10.1038/s41467-023-39336-1. Used for categories: 1, 2, 3, 5, 6. Evidence: Proteome/genome study in G. huxleyi highlighting bicarbonate transporter, beta-carbonic anhydrase, ion transport, vesicle trafficking, and candidate coccolith proteins.
- MacKinder LCM, Wheeler G, Schroeder D, von Dassow P, Riebesell U, Brownlee C (2011). Expression of biomineralization-related ion transport genes in Emiliania huxleyi. Environmental Microbiology 13(12):3250-3265. DOI: 10.1111/j.1462-2920.2011.02561.x. Used for categories: 1, 2, 3. Evidence: qRT-PCR evidence linking a putative SLC4 bicarbonate transporter, a CAX-family exchanger, V-ATPase, and GPA-associated responses to calcification.
- Taylor AR, Chrachri A, Wheeler G, Goddard H, Brownlee C (2011). A voltage-gated H+ channel underlying pH homeostasis in calcifying coccolithophores. PLoS Biology 9(6):e1001085. DOI: 10.1371/journal.pbio.1001085. Used for categories: 2. Evidence: Demonstrates Hv1-mediated proton efflux as a key pH homeostasis mechanism in calcifying coccolithophores.
- Quinn P, Bowers RM, Zhang X, et al. (2006). cDNA microarrays as a tool for identification of biomineralization proteins in the coccolithophorid Emiliania huxleyi (Haptophyta). Applied and Environmental Microbiology 72(8):5512-5526. DOI: 10.1128/AEM.00343-06. Used for categories: 1, 3, 5. Evidence: Calcification-associated transcript profiling identified gamma-carbonic anhydrase and vesicle-trafficking factors including SNAP/RabGAP candidates.
- Nam O, Suzuki I, Shiraiwa Y, Jin ES (2020). Association of Phosphatidylinositol-Specific Phospholipase C with Calcium-Induced Biomineralization in the Coccolithophore Emiliania huxleyi. Microorganisms 8(9):1389. DOI: 10.3390/microorganisms8091389. Used for categories: 6. Evidence: Supports PI-PLC as a calcification-associated signaling component during calcium-induced biomineralization.
- Kayano K, Shiraiwa Y (2009). Physiological regulation of coccolith polysaccharide production by phosphate availability in the coccolithophorid Emiliania huxleyi. Plant and Cell Physiology 50(8):1522-1531. DOI: 10.1093/pcp/pcp097. Used for categories: 4. Evidence: Direct evidence that coccolith polysaccharide production is coupled to calcification and regulated physiologically.
- Dedman CJ, Chauhan N, González-Lanchas A, et al. (2024). Exploring proteins within the coccolith matrix. Scientific Reports 14:31821. DOI: 10.1038/s41598-024-83052-9. Used for categories: 3, 4, 6. Evidence: Cross-species coccolith-matrix proteomics highlighting pentapeptide repeats, 14-3-3 domains, SAM domains, protease inhibitors, and glycan-remodeling enzymes.

## Category Notes

1. Inorganic-carbon acquisition: built around carbonic anhydrases and bicarbonate/anion transporters, motivated primarily by Skeffington 2023, MacKinder 2011, and Quinn 2006.
2. Calcium and pH homeostasis: emphasizes Ca2+ pumps/exchangers, V-ATPases, and Hv1 because those have the strongest direct coccolithophore evidence.
3. Matrix/templating proteins: includes acidic proteins, GPA-linked annotations, adhesion-like domains, and pentapeptide-repeat proteins; this category mixes direct and inferential evidence.
4. Matrix-polysaccharide enzymes: targets CAP-related biosynthesis/remodeling enzymes because CAPs are central to coccolith morphogenesis.
5. Vesicle trafficking: includes SNARE/Rab/AP2 systems plus coat and cytoskeleton-linked trafficking factors because coccolith growth occurs in a Golgi-derived vesicle.
6. Signaling/regulators: includes PI-PLC, 14-3-3, kinases, SAM-domain proteins, calcium sensors, and broad transcription-factor annotations; this is the least specific category and should be treated as an upstream-candidate set.

## Output Files

- One FASTA file per category, named with the category slug.
- `manifest.tsv` with the matched query labels, evidence tiers, and literature references per accession/category row.

