# Coccolithophore calcification protein retrieval: references and evidence

Retrieval date: 2026-03-27

## Taxonomic scope

- Emiliania huxleyi (NCBI taxon 2903)
- Emiliania huxleyi strain CCMP1516 (NCBI taxon 280463)
- Gephyrocapsa oceanica (NCBI taxon 38817)
- Coccolithus braarudii (NCBI taxon 221442)
- Calcidiscus leptoporus (NCBI taxon 127549)
- Scyphosphaera apsteinii (NCBI taxon 418940)
- Ochrosphaera neapolitana (NCBI taxon 35137)
- Chrysotila carterae (NCBI taxon 13221)

## Retrieval logic

This dataset was downloaded from UniProt for the specified 7-species coccolithophore scope. Retrieval was intentionally broad within literature-supported protein families to favor exhaustiveness for downstream curation. Category FASTA files are query-defined, not manually accession-by-accession validated. Broad bins such as trafficking and signaling therefore likely contain false positives alongside plausible calcification-associated candidates.

### Inorganic-carbon acquisition and carbonate chemistry

Carbonic anhydrases and inorganic-carbon transport systems linked to dissolved inorganic carbon delivery and carbonate chemistry near the calcifying system.

UniProt query terms used:
- `protein_name:"carbonic anhydrase"`
- `protein_name:"bicarbonate transporter"`
- `protein_name:"anion exchanger"`
- `protein_name:"sodium bicarbonate cotransporter"`
- `protein_name:"chloride bicarbonate exchanger"`
- `protein_name:"solute carrier family 4"`
- `protein_name:"solute carrier family 26"`
- `gene:slc4`
- `gene:slc26`

Evidence references:
- **A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.** (2023). Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.. *Nature Communications*. DOI: [10.1038/s41467-023-39336-1](https://doi.org/10.1038/s41467-023-39336-1); PMID: 37353496. Joint proteomic and genomic analysis highlighted a bicarbonate transporter and a beta-carbonic anhydrase among strong calcification candidates in coccolithophores, supporting retrieval of carbonic anhydrases and bicarbonate or anion transport systems.

### Calcium delivery and proton or pH homeostasis

Ca2+ pumps and exchangers, Na+/Ca2+ transport systems, V-type ATPases, and proton channels implicated in supplying calcium or removing calcification-derived protons.

UniProt query terms used:
- `protein_name:"calcium-transporting ATPase"`
- `protein_name:"calcium ATPase"`
- `protein_name:"cation exchanger"`
- `protein_name:"sodium calcium exchanger"`
- `protein_name:"sodium potassium calcium exchanger"`
- `protein_name:"solute carrier family 24"`
- `protein_name:"vacuolar ATPase"`
- `protein_name:"V-type proton ATPase"`
- `protein_name:"proton ATPase"`
- `protein_name:"proton channel"`
- `protein_name:"voltage-gated proton channel"`
- `gene:cax`
- `gene:slc24`
- `gene:hvcn`
- `gene:hv1`
- `gene:ncx`
- `gene:nckx`

Evidence references:
- **A voltage-gated H+ channel underlying pH homeostasis in calcifying coccolithophores.** (2011). Taylor AR, Chrachri A, Wheeler G, Goddard H, Brownlee C.. *PLoS Biology*. DOI: [10.1371/journal.pbio.1001085](https://doi.org/10.1371/journal.pbio.1001085); PMID: 21713028. Established the role of a voltage-gated proton channel in calcifying coccolithophores, motivating inclusion of proton channels and other proton-handling proteins.
- **Reduced H+ channel activity disrupts pH homeostasis and calcification in coccolithophores at low ocean pH.** (2022). Kottmeier DM, Chrachri A, Langer G, Helliwell KE, Wheeler GL, Brownlee C.. *Proceedings of the National Academy of Sciences*. DOI: [10.1073/pnas.2118009119](https://doi.org/10.1073/pnas.2118009119); PMID: 35522711. Showed that reduced proton-channel activity perturbs pH regulation and calcification, reinforcing inclusion of Hv1-like proton channels and pH-homeostasis machinery.
- **Dynamic change of calcium-rich compartments during coccolithophore biomineralization.** (2025). Triccas A, Chevrier DM, Verezhak M, Ihli J, Guizar-Sicairos M, Holler M, Scheffel A, Ozaki N, Chamard V, Wood R, Grünewald TA, Nudelman F.. *Science Advances*. DOI: [10.1126/sciadv.adv0618](https://doi.org/10.1126/sciadv.adv0618); PMID: 40700501. Recent cell-biological evidence on calcium-rich compartments supports intensive searching for Ca2+ pumps, exchangers, and associated proton-balance systems in calcifying coccolithophores.

### Organic matrix, crystal templating, and adhesion proteins

Acidic and adhesion-like proteins that may bind ions, interact with coccolith-associated polysaccharides, or template crystal growth and morphology.

UniProt query terms used:
- `protein_name:"acidic protein"`
- `protein_name:"matrix protein"`
- `protein_name:lectin`
- `protein_name:fibronectin`
- `protein_name:"MAM domain"`
- `protein_name:SEL1`
- `protein_name:adhesion`
- `protein_name:"low complexity"`
- `gene:gpa`

Evidence references:
- **Exploring proteins within the coccolith matrix.** (2024). Dedman CJ, Chauhan N, González-Lanchas A, Baldreki C, Dowle AA, Larson TR, Lee RBY, Rickaby REM.. *Scientific Reports*. DOI: [10.1038/s41598-024-83052-9](https://doi.org/10.1038/s41598-024-83052-9); PMID: 39738514. Coccolith matrix proteomics supports inclusion of acidic matrix proteins and other matrix-associated proteins in templating and mineral-interacting categories.
- **A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.** (2023). Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.. *Nature Communications*. DOI: [10.1038/s41467-023-39336-1](https://doi.org/10.1038/s41467-023-39336-1); PMID: 37353496. The same integrative study also supports matrix-related candidates and contextualizes acidic or scaffold-associated proteins around coccolith biomineralization.

### Matrix-polysaccharide biosynthesis and remodeling

Glycan synthesis, sulfation, extension, trimming, and recycling functions potentially involved in coccolith-associated polysaccharide and base-plate scaffolds.

UniProt query terms used:
- `protein_name:glycosyltransferase`
- `protein_name:sulfotransferase`
- `protein_name:"polysaccharide synthase"`
- `protein_name:"glycoside hydrolase"`
- `protein_name:glycosidase`
- `protein_name:mannosidase`
- `protein_name:galactosyltransferase`
- `protein_name:fucosyltransferase`
- `protein_name:xylosyltransferase`
- `protein_name:glucuronosyltransferase`
- `protein_name:glucosyltransferase`
- `protein_name:"carbohydrate esterase"`
- `protein_name:"polysaccharide deacetylase"`

Evidence references:
- **A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.** (2023). Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.. *Nature Communications*. DOI: [10.1038/s41467-023-39336-1](https://doi.org/10.1038/s41467-023-39336-1); PMID: 37353496. Coccolith and coccosphere proteomes contained carbohydrate-metabolism proteins near the calcification machinery, supporting glycosylation and glycan-remodeling retrieval bins.
- **Exploring proteins within the coccolith matrix.** (2024). Dedman CJ, Chauhan N, González-Lanchas A, Baldreki C, Dowle AA, Larson TR, Lee RBY, Rickaby REM.. *Scientific Reports*. DOI: [10.1038/s41598-024-83052-9](https://doi.org/10.1038/s41598-024-83052-9); PMID: 39738514. Matrix-focused proteomics is consistent with searching for enzymes that build or remodel coccolith-associated polysaccharide scaffolds.

### Coccolith-vesicle biogenesis, trafficking, and membrane remodeling

Vesicle targeting, docking, fusion, coat, adaptor, membrane-remodeling, and cytoskeleton-linked trafficking proteins potentially involved in coccolith vesicle dynamics.

UniProt query terms used:
- `protein_name:SNARE`
- `protein_name:syntaxin`
- `protein_name:synaptobrevin`
- `protein_name:"vesicle-associated membrane"`
- `protein_name:Rab`
- `protein_name:adaptin`
- `protein_name:clathrin`
- `protein_name:coatomer`
- `protein_name:COPI`
- `protein_name:COPII`
- `protein_name:exocyst`
- `protein_name:dynamin`
- `protein_name:myosin`
- `protein_name:kinesin`
- `protein_name:dynein`
- `protein_name:"sorting nexin"`

Evidence references:
- **The role of the cytoskeleton in biomineralisation in haptophyte algae.** (2017). Durak GM, Brownlee C, Wheeler GL.. *Scientific Reports*. DOI: [10.1038/s41598-017-15562-8](https://doi.org/10.1038/s41598-017-15562-8); PMID: 29133928. Experimental work on actin and microtubule disruption supports involvement of the cytoskeleton and trafficking-related machinery in coccolith secretion and vesicle dynamics.
- **A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.** (2023). Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.. *Nature Communications*. DOI: [10.1038/s41467-023-39336-1](https://doi.org/10.1038/s41467-023-39336-1); PMID: 37353496. Recent coccolith-associated proteomics additionally motivates broad retrieval of vesicle-trafficking and membrane-remodeling proteins linked to the coccolith vesicle.

### Signaling and gene-control regulators

Upstream signaling and regulatory proteins that can couple calcium, stress, or developmental state to transport, secretion, or coccolith vesicle behavior.

UniProt query terms used:
- `protein_name:calmodulin`
- `protein_name:"calcium-binding protein"`
- `protein_name:"calcium-dependent protein kinase"`
- `protein_name:"serine threonine-protein kinase"`
- `protein_name:"receptor-like kinase"`
- `protein_name:"phosphoinositide phospholipase C"`
- `protein_name:"phospholipase C"`
- `protein_name:"14-3-3"`
- `protein_name:"SAM domain"`
- `protein_name:"transcription factor"`
- `protein_name:"EF-hand"`
- `protein_name:calcineurin`

Evidence references:
- **Association of Phosphatidylinositol-Specific Phospholipase C with Calcium-Induced Biomineralization in the Coccolithophore Emiliania huxleyi.** (2020). Nam O, Suzuki I, Shiraiwa Y, Jin E.. *Microorganisms*. DOI: [10.3390/microorganisms8091389](https://doi.org/10.3390/microorganisms8091389); PMID: 32927844. Directly links phosphoinositide-specific phospholipase C activity to calcium-induced biomineralization, justifying inclusion of phospholipase C and related signaling components.
- **A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.** (2023). Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.. *Nature Communications*. DOI: [10.1038/s41467-023-39336-1](https://doi.org/10.1038/s41467-023-39336-1); PMID: 37353496. Provides support for signaling proteins such as receptor-like kinases, 14-3-3 proteins, and SAM-domain proteins around the calcification machinery.

### Additional ion transport-related functions

Broad auxiliary ion-transport proteins that may contribute to coccolithophore ion balance, vesicle chemistry, or membrane potential, including sodium, chloride, potassium, magnesium, sulfate, phosphate, and trace-metal transport systems.

UniProt query terms used:
- `protein_name:"sodium hydrogen exchanger"`
- `protein_name:"Na+/H+ exchanger"`
- `protein_name:"sodium proton exchanger"`
- `protein_name:"sodium transporter"`
- `protein_name:"chloride channel"`
- `protein_name:"chloride transporter"`
- `protein_name:"chloride channel protein"`
- `protein_name:"potassium channel"`
- `protein_name:"potassium transporter"`
- `protein_name:"magnesium transporter"`
- `protein_name:"sulfate transporter"`
- `protein_name:"phosphate transporter"`
- `protein_name:"metal ion transporter"`
- `protein_name:"zinc transporter"`
- `protein_name:"iron transporter"`
- `protein_name:"copper transporter"`
- `protein_name:"manganese transporter"`
- `protein_name:"cation diffusion facilitator"`
- `protein_name:"ABC transporter"`
- `gene:nhx`
- `gene:nhe`
- `gene:clc`
- `gene:kch`
- `gene:ktr`
- `gene:mgt`
- `gene:corA`
- `gene:sultr`
- `gene:pht`
- `gene:zip`
- `gene:znt`
- `gene:ctr`
- `gene:ftr`

Evidence references:
- **A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.** (2023). Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.. *Nature Communications*. DOI: [10.1038/s41467-023-39336-1](https://doi.org/10.1038/s41467-023-39336-1); PMID: 37353496. Integrative coccolithophore proteomics and genomics supports broad consideration of auxiliary transport systems beyond core calcium and bicarbonate machinery, especially where ion balance and vesicle chemistry may intersect with biomineralization.
- **Uncertain fate of pelagic calcifying protists: a cellular perspective on a changing ocean.** (2025). Liu H, Brownlee C, Wheeler GL, Taylor AR, Gibbs SJ, Monteiro FM.. *ISME Journal*. DOI: [10.1093/ismejo/wraf007](https://doi.org/10.1093/ismejo/wraf007); PMID: 39982421. This review emphasizes broader cellular ion-regulatory demands of coccolithophore calcification and environmental response, supporting an auxiliary bin for non-core but potentially relevant ion transporters.

## Key caveats

- UniProt records in these taxa are predominantly unreviewed; annotation specificity varies strongly by category.
- The same accession can appear in multiple category FASTA files when it matches multiple family-level search terms.
- Matrix, trafficking, and signaling bins are biologically justified but broader and more inferential than the transporter-focused bins.
- If you want, this retrieval can be followed by stricter evidence-tiering such as a literature-backed shortlist or an annotation-score filtered shortlist.
