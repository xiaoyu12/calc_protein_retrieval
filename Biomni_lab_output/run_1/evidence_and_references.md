# Evidence and References for Coccolithophore Calcification Protein Dataset

## Overview

This document provides the scientific rationale, evidence base, and literature references for each protein category in the coccolithophore calcification protein dataset. All proteins were retrieved from UniProt (https://rest.uniprot.org) restricted to four confirmed calcifying orders of Prymnesiophyceae: **Isochrysidales** (taxid 73020), **Coccolithales** (taxid 418917), **Zygodiscales** (taxid 418921), and **Syracosphaerales** (taxid 418928).

### Dataset Summary

| Category | File | Proteins |
|----------|------|----------|
| Cat 1: Inorganic-carbon acquisition & carbonate chemistry | cat1_inorganic_carbon_acquisition_dedup.fasta | 217 |
| Cat 2: Calcium delivery & proton/pH homeostasis | cat2_calcium_delivery_pH_homeostasis_dedup.fasta | 915 |
| Cat 3: Organic matrix / crystal templating / adhesion | cat3_organic_matrix_templating_dedup.fasta | 1,714 |
| Cat 4: Matrix-polysaccharide biosynthesis & remodeling | cat4_polysaccharide_biosynthesis_dedup.fasta | 4,905 |
| Cat 5: Vesicle biogenesis, trafficking & membrane remodeling | cat5_vesicle_trafficking_dedup.fasta | 3,206 |
| Cat 6: Signaling & gene-control regulators | cat6_signaling_gene_control_dedup.fasta | 7,241 |
| **TOTAL (unique, deduplicated)** | master_protein_summary.csv | **18,198** |

Proteins appearing in multiple categories are assigned to the highest-priority category (Cat 1 > Cat 2 > ... > Cat 6). The master_protein_summary.csv file records all category memberships.

### Dominant species in dataset
- *Emiliania huxleyi* (all strains combined): ~11,959 proteins
- *Chrysotila carterae*: 2,595 proteins
- *Calcidiscus leptoporus*: 1,936 proteins
- *Coccolithus braarudii*: 1,622 proteins
- *Isochrysis galbana*, *Gephyrocapsa oceanica*, *Tisochrysis lutea*, others: ~86 proteins

---

## Category 1: Inorganic-Carbon Acquisition & Carbonate Chemistry (217 proteins)

### Biological rationale
Coccolithophores must supply dissolved inorganic carbon (DIC) to the coccolith vesicle for CaCO3 precipitation. This requires interconversion of CO2 and HCO3- and active transport of bicarbonate across membranes. Calcification and photosynthesis compete for the same DIC pool, making carbon acquisition a central regulatory node.

### Protein types included
- **Carbonic anhydrases (CA)** — alpha, beta, gamma, delta, zeta, theta types; catalyse CO2 + H2O ⇌ HCO3- + H+
- **Bicarbonate transporters** — SLC4-family anion exchangers, BicA-like transporters
- **Aquaporins / MIPs** — facilitate CO2 diffusion across membranes
- **Carbon-concentrating mechanism (CCM) proteins** — LCIB/LCIA-like components

### Key coccolithophore evidence
- Two unique carbonic anhydrase cDNAs were identified and characterised in *E. huxleyi*, with distinct expression patterns suggesting roles in both calcification and photosynthesis [Soto et al. 2006].
- Isotope-labelling experiments directly demonstrated CA activity in the calcification pathway of *E. huxleyi* [Zhang et al. 2021].
- Bicarbonate is the primary DIC source for both calcification and photosynthesis in *E. huxleyi*, with two distinct acquisition mechanisms operating simultaneously [Herfort et al. 2002].
- Calcification upregulates bicarbonate transport, increasing internal carbon supply [Grubb et al. 2024].
- Mackinder et al. (2011) used qRT-PCR to show differential expression of CA and bicarbonate transporter genes between calcifying and non-calcifying *E. huxleyi* cells.
- The 2023 joint proteomic/genomic study (Skeffington et al.) identified a beta-CA and a bicarbonate transporter as strong calcification candidates in the coccolith proteome.

### References
- Soto et al. (2006) Appl Environ Microbiol 72:5500–5511. https://doi.org/10.1128/aem.00237-06
- Zhang et al. (2021) Geochim Cosmochim Acta 292:78–93. https://doi.org/10.1016/j.gca.2020.09.008
- Herfort et al. (2002) New Phytol 156:427–436. https://doi.org/10.1046/j.1469-8137.2002.00523.x
- Grubb et al. (2024) Limnol Oceanogr 69. https://doi.org/10.1002/lno.12656
- Mackinder et al. (2011) Environ Microbiol 13:3250–3265. https://doi.org/10.1111/j.1462-2920.2011.02561.x
- Mackinder et al. (2010) Geomicrobiol J 27:585–595. https://doi.org/10.1080/01490451003703014
- Skeffington et al. (2023) Nat Commun 14. https://doi.org/10.1038/s41467-023-39336-1
- Paasche (2001) Phycologia 40:503–529. https://doi.org/10.2216/i0031-8884-40-6-503.1
- Richier et al. (2010) Mar Biol 158:551–560. https://doi.org/10.1007/s00227-010-1580-8

---

## Category 2: Calcium Delivery & Proton/pH Homeostasis (915 proteins)

### Biological rationale
CaCO3 precipitation (Ca2+ + CO32- → CaCO3) releases H+ and consumes Ca2+. The cell must continuously supply Ca2+ to the coccolith vesicle and export the H+ produced, or calcification will stall. This requires a suite of Ca2+ transporters, Ca2+/H+ exchangers, V-type ATPases, and proton channels working in concert.

### Protein types included
- **P-type Ca2+-ATPases** (SERCA-like, PMCA-like) — active Ca2+ pumps on ER and plasma membrane
- **Ca2+/H+ exchangers (CAX)** — cation/proton antiporters that exchange Ca2+ for H+
- **Na+/Ca2+ exchangers (NCX/NCKX/SLC24)** — secondary active Ca2+ transport
- **V-type H+-ATPases** — vacuolar proton pumps on the coccolith vesicle membrane
- **Hv1 voltage-gated proton channels** — plasma membrane H+ extrusion during calcification
- **Na+/H+ exchangers (NHE)** — cytosolic pH regulation
- **H+-pyrophosphatases** — alternative proton pumps
- **Ca2+ channels** — Ca2+ entry from external medium or ER stores

### Key coccolithophore evidence
- V-type ATPase (V0 subunit c) was cloned from *Pleurochrysis* and immunolocalised to the coccolith vesicle membrane — the first direct molecular evidence for a proton pump in coccolithogenesis [Corstjens et al. 2001].
- Both V-type and P-type Ca2+-stimulated ATPases were biochemically characterised in *Pleurochrysis* membranes, with the V-type localised to the coccolith vesicle and the P-type to the plasma membrane [Araki & González 1998].
- The Hv1 voltage-gated proton channel was identified in *E. huxleyi* and *C. braarudii* and shown to be essential for pH homeostasis during calcification; its inhibition disrupts coccolith formation [Taylor et al. 2011; Kottmeier et al. 2022].
- CAX-like Ca2+/H+ exchangers and SLC24-type Na+/Ca2+,K+ exchangers were identified as upregulated in calcifying *E. huxleyi* cells by qRT-PCR [Mackinder et al. 2011].
- Dynamic calcium-rich compartments (distinct from the coccolith vesicle) were visualised by cryo-X-ray tomography, implying active Ca2+ storage and transport machinery [Triccas et al. 2025].
- A vacuole-like compartment concentrating disordered calcium was identified in *E. huxleyi* [Sviben et al. 2016], requiring Ca2+ transport proteins for loading.

### References
- Corstjens et al. (2001) J Phycol 37. https://doi.org/10.1046/j.1529-8817.1999.014012071.x
- Araki & González (1998) J Phycol 34. https://doi.org/10.1046/j.1529-8817.1998.340079.x
- Taylor et al. (2011) PLoS Biol 9:e1001085. https://doi.org/10.1371/journal.pbio.1001085
- Kottmeier et al. (2022) PNAS 119. https://doi.org/10.1101/2021.09.06.458185
- von Dassow (2022) PNAS 119. https://doi.org/10.1073/pnas.2206426119
- Mackinder et al. (2011) Environ Microbiol 13:3250–3265. https://doi.org/10.1111/j.1462-2920.2011.02561.x
- Triccas et al. (2025) Sci Adv 11. https://doi.org/10.1126/sciadv.adv0618
- Sviben et al. (2016) Nat Commun 7:11228. https://doi.org/10.1038/ncomms11228
- González & Read (2005) MRS Proc 873. https://doi.org/10.1557/proc-873-k4.4
- González (2005) in Biomineralisation. https://doi.org/10.1002/3527604138.ch13
- Brownlee et al. (2015) Semin Cell Dev Biol 46:11–16. https://doi.org/10.1016/j.semcdb.2015.10.027
- Taylor et al. (2017) Annu Rev Mar Sci 9:283–310. https://doi.org/10.1146/annurev-marine-122414-034032

---

## Category 3: Organic Matrix / Crystal Templating / Adhesion (1,714 proteins)

### Biological rationale
Coccolith morphology is species-specific and exquisitely controlled. The organic scaffold — comprising the base plate, acidic glycoproteins, and coccolith-associated polysaccharides (CAPs) — templates crystal nucleation, directs growth, and determines the final shape. Adhesion-domain proteins may anchor the organic matrix to the vesicle membrane or to growing calcite faces.

### Protein types included
- **GPA (coccolith-associated glycoprotein)** — the classic *E. huxleyi* acidic Ca2+-binding matrix protein
- **Acidic organic matrix proteins** — low-complexity acidic/repeat-rich proteins that bind Ca2+ and interact with CAPs
- **Biomineralization-annotated proteins** — proteins with direct UniProt annotation to biomineralisation
- **Sel1-like / TPR-repeat proteins** — putative templating/adhesion molecules (inferential; see note below)
- **Lectin-domain proteins** — C-type lectins and galectins; potential carbohydrate-binding matrix components
- **Fibronectin type III / MAM domain proteins** — adhesion-like domains found in coccolithophore proteomes
- **EGF-like domain proteins** — common in extracellular matrix and adhesion proteins
- **Calreticulin / calnexin** — ER Ca2+-binding chaperones involved in glycoprotein folding for secretion
- **Zona pellucida (ZP) domain proteins** — structural matrix proteins

### Key coccolithophore evidence
- GPA was the first characterised acidic Ca2+-binding protein from *E. huxleyi* coccoliths; it co-purifies with coccolith polysaccharides and is proposed to mediate Ca2+ binding at the nucleation site [Corstjens et al. 1998].
- Acidic polysaccharide Ph-PS-2 and associated protein(s) on the base plate rim initiate Ca2+ binding at the start of coccolith formation in *Pleurochrysis haptonemofera* [Sakurada et al. 2018].
- The 2023 joint proteomic/genomic study identified novel matrix proteins including Sel1-like and lectin-domain proteins in the coccolith proteome of *E. huxleyi* [Skeffington et al. 2023].
- Dedman et al. (2024) identified proteins within isolated coccoliths from multiple species including *E. huxleyi*, *C. braarudii*, and *C. leptoporus*, providing direct evidence for matrix protein composition.
- Coccolith crystals contain organic material localised within the calcite lattice, consistent with matrix protein occlusion during growth [Walker & Langer 2021].
- **Note on Sel1-like proteins**: Their placement here is inferential. The 2023 proteomics study identified them as calcification candidates, but direct functional evidence is lacking. They are included for completeness.

### References
- Corstjens et al. (1998) J Phycol 34. https://doi.org/10.1046/j.1529-8817.1998.340622.x
- Sakurada et al. (2018) Mar Biotechnol 20:304–312. https://doi.org/10.1007/s10126-018-9818-4
- Skeffington et al. (2023) Nat Commun 14. https://doi.org/10.1038/s41467-023-39336-1
- Dedman et al. (2024) Sci Rep 14. https://doi.org/10.1038/s41598-024-83052-9
- Walker & Langer (2021) Acta Biomater. https://doi.org/10.1016/j.actbio.2021.02.025
- Quinn et al. (2006) Appl Environ Microbiol 72:5512–5526. https://doi.org/10.1128/aem.00343-06
- Brownlee et al. (2015) Semin Cell Dev Biol 46:11–16. https://doi.org/10.1016/j.semcdb.2015.10.027
- Marzec et al. (2019) J Struct Biol. https://doi.org/10.1016/j.jsb.2019.08.007

---

## Category 4: Matrix-Polysaccharide Biosynthesis & Remodeling (4,905 proteins)

### Biological rationale
Coccolith-associated polysaccharides (CAPs) are sulfated, acidic polysaccharides that are essential for coccolith morphogenesis. They regulate crystal nucleation, polymorph selection, and growth direction. CAPs are synthesised in the Golgi, transported to the coccolith vesicle, and are intimately associated with the growing calcite. This category captures the entire enzymatic machinery for CAP and glycan biosynthesis, modification, and degradation.

### Protein types included
- **Glycosyltransferases (GTs)** — build the polysaccharide backbone (GT superfamily, all families)
- **Sulfotransferases** — add sulfate groups to CAPs; sulfation is critical for CAP function
- **Polysaccharide synthases** — polymerise sugar units into long chains
- **Glycoside hydrolases (GHs)** — trim, remodel, or degrade polysaccharides
- **Sulfatases** — remove sulfate groups; involved in CAP remodelling
- **UDP-sugar metabolism enzymes** — supply activated sugar nucleotide substrates
- **Nucleotide-sugar transporters** — deliver UDP-sugars from cytosol to Golgi lumen
- **Glycan-processing enzymes** — oligosaccharyltransferases, glucosidases II (ER quality control)

### Key coccolithophore evidence
- CAPs from *Gephyrocapsa oceanica* promote calcite nucleation and control polymorph selection in vitro, demonstrating a direct role in biomineralisation [Walker et al. 2019].
- AFM studies showed that CAPs regulate calcite crystal morphology by selectively enhancing precipitation on specific crystal faces [Henriksen et al. 2004].
- An extracellular polysaccharide-rich organic layer contributes to coccosphere organisation and coccolith adhesion [Walker et al. 2018].
- Acidic polysaccharide Ph-PS-2 from *Pleurochrysis* initiates coccolith mineralisation on the base plate [Sakurada et al. 2018].
- CAPs are preserved in fossil nannoliths over geological timescales, confirming their tight association with calcite [McClelland et al. 2024].
- Coccolithophore proteomes and transcriptomes consistently contain carbohydrate-metabolism proteins near the calcification machinery [Skeffington et al. 2023; Nam et al. 2019].
- Marsh (2003) reviewed the role of acidic polysaccharides in regulating CaCO3 formation in *Pleurochrysis* and *E. huxleyi*.

### References
- Walker et al. (2019) Adv Funct Mater 29. https://doi.org/10.1002/adfm.201807168
- Henriksen et al. (2004) Am Mineral 89:1709–1716. https://doi.org/10.2138/am-2004-11-1217
- Walker et al. (2018) Front Mar Sci. https://doi.org/10.3389/fmars.2018.00306
- Sakurada et al. (2018) Mar Biotechnol 20:304–312. https://doi.org/10.1007/s10126-018-9818-4
- McClelland et al. (2024) Geochim Cosmochim Acta. https://doi.org/10.1016/j.gca.2024.09.007
- Skeffington et al. (2023) Nat Commun 14. https://doi.org/10.1038/s41467-023-39336-1
- Nam et al. (2019) PLoS ONE 14:e0221938. https://doi.org/10.1371/journal.pone.0221938
- Marsh (2003) Comp Biochem Physiol B 136:743–754. https://doi.org/10.1016/s1096-4959(03)00180-5

---

## Category 5: Vesicle Biogenesis, Trafficking & Membrane Remodeling (3,206 proteins)

### Biological rationale
Coccolith formation is an entirely intracellular process occurring within a Golgi-derived coccolith vesicle (CV). The CV must be nucleated, expanded as the coccolith grows, loaded with Ca2+, HCO3-, and CAPs, and finally fused with the plasma membrane to exocytose the mature coccolith. This requires the full eukaryotic vesicle trafficking machinery: COPI/COPII for Golgi-ER traffic, Rab GTPases for vesicle identity, SNAREs for fusion, dynamin for scission, and actin/myosin for transport.

### Protein types included
- **SNAREs** (syntaxins, VAMPs, SNAPs) — vesicle docking and fusion
- **Rab GTPases** — vesicle identity, targeting, and tethering
- **ARF GTPases** — coat recruitment and Golgi trafficking
- **Clathrin and AP adaptors** — endocytosis and post-Golgi sorting
- **COPI/COPII coat proteins** — ER-Golgi and intra-Golgi trafficking
- **Dynamin** — vesicle scission
- **Myosin / actin** — cytoskeleton-linked vesicle transport and exocytosis
- **Kinesin / dynein** — microtubule-based vesicle transport
- **Golgi-associated proteins** — golgins, COG complex, tethering factors
- **ESCRT / VPS** — endosomal sorting
- **Annexins** — Ca2+-dependent membrane binding
- **Exocyst complex** — tethering for exocytosis

### Key coccolithophore evidence
- Coccolithogenesis in *Coccolithus pelagicus* was directly visualised by TEM and time-lapse imaging: the coccolith vesicle migrates from the Golgi to the cell periphery and fuses with the plasma membrane for exocytosis [Taylor et al. 2007].
- The coccolith vesicle is derived from the trans-most Golgi cisterna; Golgi organisation is therefore central to coccolithogenesis [Corstjens et al. 2001; Brownlee et al. 2015].
- Skeffington et al. (2023) identified multiple vesicle trafficking proteins in the *E. huxleyi* coccolith proteome, including Rab GTPases and SNARE-related proteins.
- Actin/myosin-linked exocytosis and membrane recovery around the coccolith vesicle have been implicated in coccolithophore cell biology [Taylor et al. 2017].
- The 2024 coccolith matrix proteomics study (Dedman et al.) identified trafficking-related proteins associated with isolated coccoliths from multiple species.
- Calcidiscus leptoporus haploid and diploid cells both produce intracellular coccoliths, with the spatial arrangement of the CV membrane affecting crystal morphology [Meyer & Taylor 2025].

### References
- Taylor et al. (2007) Eur J Phycol 42:125–136. https://doi.org/10.1080/09670260601159346
- Corstjens et al. (2001) J Phycol 37. https://doi.org/10.1046/j.1529-8817.1999.014012071.x
- Brownlee et al. (2015) Semin Cell Dev Biol 46:11–16. https://doi.org/10.1016/j.semcdb.2015.10.027
- Skeffington et al. (2023) Nat Commun 14. https://doi.org/10.1038/s41467-023-39336-1
- Taylor et al. (2017) Annu Rev Mar Sci 9:283–310. https://doi.org/10.1146/annurev-marine-122414-034032
- Dedman et al. (2024) Sci Rep 14. https://doi.org/10.1038/s41598-024-83052-9
- Meyer & Taylor (2025) J Phycol 61:466–484. https://doi.org/10.1111/jpy.70006
- Nam et al. (2019) PLoS ONE 14:e0221938. https://doi.org/10.1371/journal.pone.0221938

---

## Category 6: Signaling & Gene-Control Regulators (7,241 proteins)

### Biological rationale
Calcification is tightly regulated in response to Ca2+ availability, light, nutrient status, and developmental stage (diploid calcifying vs. haploid non-calcifying phase). Upstream signalling proteins sense these cues and coordinate the expression and activity of transport, secretion, and vesicle proteins. This is the largest category because signalling kinases and transcription factors are highly diversified in eukaryotic genomes.

### Protein types included
- **Calmodulin / EF-hand Ca2+ sensors** — primary intracellular Ca2+ sensors
- **Ca2+-dependent protein kinases (CDPKs)** — algal Ca2+ signalling effectors
- **CaM-kinases** — calmodulin-dependent kinases
- **14-3-3 proteins** — phosphoserine-binding scaffold proteins; identified in *E. huxleyi* calcification proteomics
- **Phospholipase C (PI-PLC)** — generates IP3 and DAG; directly linked to Ca2+-induced calcification in *E. huxleyi*
- **SAM-domain signalling proteins** — identified in coccolithophore calcification studies
- **Serine/threonine kinases** — receptor-like kinases and MAP kinases
- **Cyclin-dependent kinases / cyclins** — cell cycle regulation (calcification occurs in G1 phase)
- **Protein phosphatases** — PP2A and related
- **Transcription factors** — bZIP, MYB, GATA, WRKY families
- **Ubiquitin / E3 ligases** — protein turnover in signalling cascades
- **Histidine kinases / response regulators** — two-component signalling (algal-specific)
- **Guanylate / adenylate cyclases, phosphodiesterases** — cGMP/cAMP second messenger systems
- **GEFs / GAPs** — regulators of small GTPases

### Key coccolithophore evidence
- PI-PLC (phosphatidylinositol-specific phospholipase C) was directly associated with Ca2+-induced biomineralisation in *E. huxleyi*; reducing Ca2+ concentration decreased PI-PLC activity and coccolith production [Nam et al. 2020].
- 14-3-3 proteins were identified in *E. huxleyi* calcification proteomics and transcriptomics as calcification-associated [Skeffington et al. 2023; Quinn et al. 2006].
- Calcification in *E. huxleyi* occurs exclusively during the G1 phase of the cell cycle [Müller et al. 2008], implicating CDK/cyclin regulation.
- Gene expression changes in response to ocean acidification include signalling and regulatory genes [Lohbeck et al. 2014; Richier et al. 2010].
- The diploid (calcifying) and haploid (non-calcifying) life stages of *E. huxleyi* show distinct transcriptome profiles, with signalling genes differentially expressed [Rokitta et al. 2011].
- SAM-domain proteins and receptor-like serine/threonine kinases were identified as calcification candidates in the 2023 joint proteomic/genomic study [Skeffington et al. 2023].
- Regulation of CaCO3 formation in coccolithophores involves environmental sensing (N, P, light) that modulates calcification gene expression [Marsh 2003; Corstjens & González 2004].

### References
- Nam et al. (2020) Microorganisms 8:1389. https://doi.org/10.3390/microorganisms8091389
- Skeffington et al. (2023) Nat Commun 14. https://doi.org/10.1038/s41467-023-39336-1
- Quinn et al. (2006) Appl Environ Microbiol 72:5512–5526. https://doi.org/10.1128/aem.00343-06
- Müller et al. (2008) Limnol Oceanogr 53. https://doi.org/10.4319/lo.2008.53.2.0506
- Lohbeck et al. (2014) Proc R Soc B 281. https://doi.org/10.1098/rspb.2014.0003
- Richier et al. (2010) Mar Biol 158:551–560. https://doi.org/10.1007/s00227-010-1580-8
- Rokitta et al. (2011) J Phycol 47. https://doi.org/10.1111/j.1529-8817.2011.01014.x
- Marsh (2003) Comp Biochem Physiol B 136:743–754. https://doi.org/10.1016/s1096-4959(03)00180-5
- Corstjens & González (2004) J Phycol 40. https://doi.org/10.1111/j.0022-3646.2003.02-154.x
- Jones et al. (2013) PLoS ONE 8:e61868. https://doi.org/10.1371/journal.pone.0061868
- Nam et al. (2019) PLoS ONE 14:e0221938. https://doi.org/10.1371/journal.pone.0221938

---

## General Reviews and Background References

- Taylor et al. (2017) Coccolithophore Cell Biology: Chalking Up Progress. Annu Rev Mar Sci 9:283–310. https://doi.org/10.1146/annurev-marine-122414-034032
- Brownlee et al. (2015) Coccolithophore biomineralization: New questions, new answers. Semin Cell Dev Biol 46:11–16. https://doi.org/10.1016/j.semcdb.2015.10.027
- Brownlee et al. (2020) Coccolithophore calcification: Changing paradigms in changing oceans. https://doi.org/10.2139/ssrn.3600429
- Mackinder et al. (2010) Molecular Mechanisms Underlying Calcification in Coccolithophores. Geomicrobiol J 27:585–595. https://doi.org/10.1080/01490451003703014
- Paasche (2001) A review of the coccolithophorid Emiliania huxleyi. Phycologia 40:503–529. https://doi.org/10.2216/i0031-8884-40-6-503.1
- Wheeler et al. (2023) Gephyrocapsa huxleyi as a model system for coccolithophore biology. J Phycol 59:1123–1129. https://doi.org/10.1111/jpy.13404
- Müller (2019) On the Genesis and Function of Coccolithophore Calcification. Front Mar Sci 6. https://doi.org/10.3389/fmars.2019.00049

---

## Data Source

All protein sequences retrieved from UniProt (https://rest.uniprot.org/uniprotkb/search) on 2026-03-22.
Taxonomy filter: Isochrysidales (73020) OR Coccolithales (418917) OR Zygodiscales (418921) OR Syracosphaerales (418928).
