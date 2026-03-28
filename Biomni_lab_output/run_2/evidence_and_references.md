# Coccolithophore Calcification-Related Proteins: Evidence & References

**Dataset:** 8,752 UniProt proteins from calcifying haptophytes, organized into six functional categories  
**Species scope:** *Gephyrocapsa huxleyi* (formerly *Emiliania huxleyi*), *Chrysotila carterae*, *Chrysotila haptonemofera*, *Calcidiscus leptoporus*, *Coccolithus braarudii*, *Gephyrocapsa oceanica*, *Ochrosphaera neapolitana*  
**Excluded (non-calcifying):** *Isochrysis galbana*, *Tisochrysis lutea*  
**Compiled:** 2026-03-26

---

## Overview of Coccolithophore Calcification

Coccolithophores are unicellular marine haptophyte algae that produce intricate calcium carbonate (calcite) scales called **coccoliths** inside a specialized Golgi-derived compartment, the **coccolith vesicle (CV)**. They account for ~50% of global oceanic calcite production and are major drivers of the marine carbon cycle [Paasche 2001; Beardall & Raven 2013]. The primary model organism is *Gephyrocapsa huxleyi* (syn. *Emiliania huxleyi*), whose genome was sequenced in 2013 [Wheeler et al. 2023].

Coccolith formation requires the coordinated delivery of Ca²⁺ and HCO₃⁻ to the CV, synthesis and secretion of an organic baseplate scale and acidic polysaccharides that template crystal growth, and finally exocytosis of the mature coccolith to the cell surface [Brownlee et al. 2015; Mackinder et al. 2010]. The six protein categories in this dataset correspond to the major molecular subsystems underpinning this process.

**Key landmark studies:**
- Skeffington et al. (2023) *Nat. Commun.* — joint proteomics + genomics of coccolithogenesis; identified novel CV-associated proteins
- Dedman et al. (2024) *Sci. Rep.* — proteomics of the coccolith matrix across multiple species
- Mackinder et al. (2011) *Environ. Microbiol.* — qRT-PCR of ion transport genes during calcification
- Quinn et al. (2006) *Appl. Environ. Microbiol.* — cDNA microarray identification of biomineralization genes
- Nam et al. (2019) *PLoS ONE* — transcriptome + proteome at varying [Ca²⁺]

---

## Category 1: Inorganic Carbon Acquisition (182 proteins)

### Biological rationale
Calcification consumes HCO₃⁻ (CaCO₃ = Ca²⁺ + HCO₃⁻ → CaCO₃ + H⁺), so coccolithophores must actively concentrate dissolved inorganic carbon (DIC). Two parallel systems operate: (1) **carbonic anhydrases (CAs)** that interconvert CO₂ and HCO₃⁻, and (2) **bicarbonate transporters** (SLC4/SLC26 family) that import HCO₃⁻ directly. Aquaporins may facilitate CO₂ diffusion across membranes.

### Key protein families

#### Carbonic anhydrases (87 entries)
CAs are the most extensively studied enzymes in coccolithophore carbon acquisition. *G. huxleyi* encodes multiple CA isoforms spanning α, β, γ, δ, and ζ classes — an unusually diverse repertoire reflecting convergent evolution of DIC-concentrating mechanisms [Soto et al. 2006].

- **EhCA1 / EhCA2** — the two founding *E. huxleyi* CAs characterized by Soto et al. (2006); EhCA1 is predicted extracellular (periplasmic), EhCA2 is cytoplasmic. Both are upregulated in calcifying diploid cells vs. non-calcifying haploid cells [Rokitta et al. 2011].
- **δ-CA (TWCA1)** — a unique θ/δ-class CA first described in diatoms but also present in *G. huxleyi*; localizes to the chloroplast and contributes to the carbon-concentrating mechanism (CCM) for photosynthesis.
- Isotope-labelling experiments confirm that CA activity is present in the calcification pathway of *E. huxleyi*, though its activity does not change significantly between high- and low-CO₂ treatments [Zhang et al. 2021].
- CA transcripts are significantly downregulated under low pH/high pCO₂ [Richier et al. 2010], consistent with reduced demand for CO₂ hydration when external HCO₃⁻ is abundant.

**Evidence:** Soto et al. 2006 (AEM 72:5500); Zhang et al. 2021 (GCA 292:78); Richier et al. 2010 (Mar. Biol. 158:551); Rokitta et al. 2011 (J. Phycol. 47)

#### Bicarbonate transporters (SLC4/SLC26 family)
- Mackinder et al. (2011) demonstrated by qRT-PCR that multiple HCO₃⁻ transporter transcripts are upregulated in calcifying cells, including SLC4-type anion exchangers and SLC26-type sulfate/bicarbonate transporters.
- Calcification increases internal carbon supply and bicarbonate transport capacity, supporting both calcification and photosynthesis [Grubb et al. 2024].
- Herfort et al. (2002) showed biphasic kinetics of DIC use in *E. huxleyi*, consistent with two distinct HCO₃⁻ acquisition mechanisms operating at different affinities.

**Evidence:** Mackinder et al. 2011 (Environ. Microbiol. 13:3250); Herfort et al. 2002 (New Phytol. 156:427); Grubb et al. 2024 (Limnol. Oceanogr. 69)

#### Aquaporins
Aquaporins (AQPs) in the MIP superfamily can facilitate CO₂ diffusion across membranes. Several AQP-like sequences are present in the *G. huxleyi* genome and are included in this category based on their potential role in CO₂ permeability at the CV membrane.

---

## Category 2: Calcium Delivery and pH Homeostasis (1,437 proteins)

### Biological rationale
The coccolith vesicle must accumulate Ca²⁺ to millimolar concentrations while maintaining a slightly alkaline lumen pH (>8) to favour calcite precipitation. This requires: (1) active Ca²⁺ import into the CV, (2) H⁺ export from the CV to counteract the protons generated by CaCO₃ precipitation, and (3) cytoplasmic Ca²⁺ buffering to prevent toxic Ca²⁺ overload. A vacuole-like compartment (VLC) distinct from the CV has been identified as a pre-calcification Ca²⁺ storage pool [Sviben et al. 2016; Triccas et al. 2025].

### Key protein families

#### V-type H⁺-ATPase (V-ATPase; 74 subunit entries)
The V-ATPase is the primary proton pump on the CV membrane. It acidifies the CV lumen during coccolith formation, which paradoxically is required to drive Ca²⁺ import via Ca²⁺/H⁺ antiporters (CAX proteins). The V-ATPase was biochemically characterized on isolated CV membranes from *Pleurochrysis* sp. by Araki & González (1998), who showed it is a V-type (not P-type) ATPase. González & Read (2005) confirmed V-ATPase localization to the CV membrane and showed that its gene is directly linked to calcification.

The V-ATPase is a multi-subunit complex (V₁ catalytic sector + V₀ membrane sector). This dataset contains entries for subunits A, B, C, D, E, F, G, H (V₁) and subunits a, c, c'', d, e (V₀), as well as assembly factors. Voltage-gated proton channels (Hv1) may work in concert with V-ATPase to regulate CV pH [von Dassow 2022].

**Evidence:** Araki & González 1998 (J. Phycol. 34); González & Read 2005 (MRS Proc. 873); von Dassow 2022 (PNAS 119); Mackinder et al. 2011

#### Ca²⁺/H⁺ exchangers — CAX family (126 entries)
CAX (Cation/H⁺ Exchanger) proteins use the H⁺ gradient generated by V-ATPase to drive Ca²⁺ into the CV. Mackinder et al. (2011) showed that *G. huxleyi* CAX transcripts are strongly upregulated in calcifying cells and that CAX expression correlates with calcification rate. The *G. huxleyi* genome encodes an expanded CAX family (~10 members), suggesting functional diversification for different Ca²⁺ transport contexts (CV loading, VLC storage, cytoplasmic buffering).

**Evidence:** Mackinder et al. 2011; Mackinder et al. 2010 (Geomicrobiol. J. 27:585); Pittman & Hirschi 2024 (Plant Biol.)

#### P-type Ca²⁺-ATPases (PMCA/SERCA-type)
P-type Ca²⁺-ATPases pump Ca²⁺ against its electrochemical gradient using ATP hydrolysis. Araki & González (1998) identified a P-type Ca²⁺-ATPase on the plasma membrane of *Pleurochrysis* sp., distinct from the V-type ATPase on the CV. These likely mediate Ca²⁺ uptake from seawater and cytoplasmic Ca²⁺ clearance.

**Evidence:** Araki & González 1998; Mackinder et al. 2010

#### Calmodulin and EF-hand Ca²⁺-binding proteins
Calmodulin (CaM) and related EF-hand proteins serve as cytoplasmic Ca²⁺ sensors that transduce Ca²⁺ signals into downstream responses. Nam et al. (2019) identified calmodulin and calmodulin-binding proteins as differentially expressed in *E. huxleyi* at varying [Ca²⁺], consistent with a role in sensing Ca²⁺ availability for calcification. CDPKs (calcium-dependent protein kinases; see Category 6) are the primary effectors of CaM-like Ca²⁺ signals in algae.

**Evidence:** Nam et al. 2019; Mackinder et al. 2010

#### Vacuole-like compartment (VLC) and calcium storage
Sviben et al. (2016) used cryo-electron microscopy and nano-SIMS to identify a VLC in *G. huxleyi* that concentrates a disordered (amorphous) calcium phase prior to delivery to the CV. Triccas et al. (2025) used ptychographic X-ray computed tomography to show that these calcium-rich compartments are dynamic and change during the calcification cycle. The molecular identity of VLC Ca²⁺ transporters remains incompletely resolved but likely includes CAX and P-type ATPase family members.

**Evidence:** Sviben et al. 2016 (Nat. Commun. 7:11228); Triccas et al. 2025 (Sci. Adv. 11)

---

## Category 3: Organic Matrix and Crystal Templating (707 proteins)

### Biological rationale
Coccolith morphology is species-specific and exquisitely controlled, implying that organic molecules within the CV direct crystal nucleation, growth, and habit. The organic matrix comprises: (1) an **organic baseplate scale** (cellulose-based) that serves as the nucleating substrate, (2) **coccolith-associated polysaccharides (CAPs)** that modulate crystal growth, and (3) **matrix proteins** (GPA, CSAP) that bind Ca²⁺ and interact with the growing calcite surface.

### Key protein families

#### GPA — Gephyrocapsa/Emiliania huxleyi Polysaccharide-Associated protein
GPA is the best-characterized coccolithophore-specific matrix protein. It was first isolated by Corstjens et al. (1998) from intracellular polysaccharide fractions of calcifying *E. huxleyi* B-type cells. GPA is a large (~200 kDa) acidic protein with repetitive EEEE-motif sequences that bind Ca²⁺ with high affinity. It co-purifies with coccolith polysaccharide and is immunolocalized to the CV and mature coccoliths.

Three GPA accessions are present in this dataset:
- **Q9ZTY0** — *G. huxleyi* GPA (canonical sequence; 1,138 aa)
- **Q3ZS30** — annotated as "Putative calcium binding protein" with characteristic EEEE repeats; confirmed as GPA-related
- **R1G7L2** — *G. huxleyi* GPA variant

GPA is absent from non-calcifying haploid cells, confirming its calcification-specific role [Rokitta et al. 2011; Quinn et al. 2006].

**Evidence:** Corstjens et al. 1998 (J. Phycol. 34:622); Quinn et al. 2006 (AEM 72:5512); Rokitta et al. 2011

#### CSAP-1 and CSAP-2 (Coccolith Scale-Associated Proteins)
CSAP-1 (**F7IX65**) and CSAP-2 (**F1SWF0**) were identified by Skeffington et al. (2023) in their joint proteomic/genomic study of coccolithogenesis. These proteins contain MAM (meprin/A5-protein/receptor tyrosine phosphatase mu) domains and fibronectin type III repeats, suggesting roles in protein-protein and protein-polysaccharide interactions within the organic matrix. They are among the most abundant proteins in the coccolith proteome.

**Evidence:** Skeffington et al. 2023 (Nat. Commun. 14); Dedman et al. 2024 (Sci. Rep. 14)

#### Coccolith-associated polysaccharides (CAPs) — biosynthetic enzymes
CAPs are sulfated, acidic polysaccharides (containing galacturonic acid, mannose, xylose, rhamnose) that inhibit CaCO₃ precipitation in vitro and regulate crystal morphology in vivo [Borman et al. 1987; Henriksen et al. 2004]. Walker et al. (2018) showed that CAPs from *G. oceanica* promote calcite (not aragonite) nucleation in vitro, demonstrating polymorph selectivity. The biosynthetic enzymes for CAPs (glycosyltransferases, sulfotransferases, UDP-sugar enzymes) are captured in Category 4; Category 3 contains the structural/matrix proteins that interact with CAPs.

**Evidence:** Borman et al. 1987 (J. Phycol. 23); Henriksen et al. 2004 (Am. Mineral. 89:1709); Walker et al. 2018 (Adv. Funct. Mater. 29); Kayano & Shiraiwa 2009 (Plant Cell Physiol. 50:1522)

#### CMAP — Coccolith Matrix Acidic Polysaccharide (*Chrysotila haptonemofera*)
Ozaki et al. (2007) isolated CMAP from *Pleurochrysis haptonemofera* (now *Chrysotila haptonemofera*) coccoliths. CMAP is a novel highly acidic polysaccharide with strong inhibitory activity on CaCO₃ precipitation, distinct from *E. huxleyi* CAPs in composition. Its biosynthetic enzymes are represented in Category 4.

**Evidence:** Ozaki et al. 2007 (BBRC 357:1172)

#### Lectin-like and EGF-domain proteins
Dedman et al. (2024) identified multiple lectin-domain and EGF-repeat proteins in the coccolith matrix proteome across *G. huxleyi*, *C. braarudii*, and *C. leptoporus*. These likely mediate carbohydrate recognition and protein-polysaccharide interactions within the organic matrix.

#### TPR/Sel1-like repeat proteins
TPR (tetratricopeptide repeat) and Sel1-like proteins are scaffold proteins that mediate protein-protein interactions. Several are present in the coccolith matrix proteome [Skeffington et al. 2023; Dedman et al. 2024] and may organize the organic matrix architecture.

#### Cellulose synthase-like / baseplate scale proteins
The organic baseplate scale is a cellulose-based structure that acts as the nucleating template for coccolith calcite [Marsh 2003; Marzec et al. 2019]. Cellulose synthase-like enzymes and associated proteins are included in this category.

**Evidence:** Marsh 2003 (Comp. Biochem. Physiol. B 136:743); Marzec et al. 2019 (J. Struct. Biol.); Taylor et al. 2007 (Eur. J. Phycol. 42:125)

---

## Category 4: Polysaccharide Biosynthesis and Remodeling (2,901 proteins)

### Biological rationale
This is the largest category, reflecting the central importance of polysaccharide metabolism in coccolithophore biology. CAPs and the organic baseplate scale are polysaccharide-based structures essential for coccolith formation. Additionally, coccolithophores produce cell-surface polysaccharides, storage glucans, and sulfated glycoconjugates. The biosynthetic machinery for all these is captured here.

### Key protein families

#### Carbohydrate sulfotransferases (580 entries)
Sulfation of CAPs is critical for their Ca²⁺-binding and crystal-inhibitory properties [Borman et al. 1987; Jones et al. 1979]. The *G. huxleyi* genome encodes a massively expanded family of carbohydrate sulfotransferases (~200+ genes), far exceeding other algae. This expansion is thought to reflect the diversity of sulfated polysaccharides produced by different *E. huxleyi* strains (type A vs. type B coccoliths have distinct CAP compositions).

**Evidence:** Borman et al. 1987; de Jong et al. 1979 (Eur. J. Biochem. 99:559); Read et al. 2013 (*G. huxleyi* genome paper)

#### Glycosyltransferases (1,020 entries)
Glycosyltransferases (GTs) catalyze the transfer of sugar residues from nucleotide-sugar donors to acceptor molecules, building the polysaccharide backbone of CAPs and the baseplate scale. The large number of GT entries reflects both the diversity of CAP structures and the general importance of glycosylation in coccolithophore cell biology.

#### Glycoside hydrolases
Glycoside hydrolases (GHs) remodel polysaccharides by cleaving glycosidic bonds. They may be involved in CAP processing, cell wall remodeling, and turnover of the organic matrix after coccolith exocytosis.

#### UDP-sugar biosynthetic enzymes
UDP-glucose, UDP-galactose, UDP-glucuronic acid, UDP-xylose, and UDP-rhamnose are the nucleotide-sugar donors for CAP biosynthesis. The corresponding biosynthetic enzymes (epimerases, dehydratases, pyrophosphorylases) are well-represented in this category.

#### Polysaccharide lyases and esterases
These enzymes modify the degree of polymerization and esterification of polysaccharides, potentially fine-tuning CAP properties.

**Evidence:** Kayano & Shiraiwa 2009; Walker et al. 2018; Henriksen et al. 2004; Marsh 2003

---

## Category 5: Vesicle Biogenesis and Trafficking (1,962 proteins)

### Biological rationale
Coccolith formation is an entirely intracellular process confined within the CV, a Golgi-derived vesicle [Brownlee et al. 2015]. The CV must be: (1) generated from the Golgi, (2) loaded with Ca²⁺, HCO₃⁻, and organic matrix components, (3) expanded as the coccolith grows, and (4) fused with the plasma membrane to exocytose the mature coccolith. All steps require the eukaryotic vesicle trafficking machinery. Taylor et al. (2007) used time-lapse imaging to show that *C. braarudii* exocytoses a single coccolith in ~1 hour, implying rapid and efficient vesicle fusion.

### Key protein families

#### Dynamins (58 entries)
Dynamins are GTPases that mediate membrane fission during vesicle budding. They are required for CV biogenesis from the Golgi and for endocytic recycling of CV membrane components. The large number of dynamin entries in *G. huxleyi* (vs. other algae) may reflect the high rate of CV production during active calcification.

**Evidence:** Brownlee et al. 2015 (Semin. Cell Dev. Biol. 46:11); Taylor et al. 2007

#### SNARE proteins (syntaxins, VAMPs, SNAPs)
SNAREs drive membrane fusion by forming trans-SNARE complexes between vesicle (v-SNARE) and target (t-SNARE) membranes. For coccolith exocytosis, a specific set of SNAREs must mediate CV fusion with the plasma membrane. Skeffington et al. (2023) identified several SNARE-domain proteins enriched in calcifying cells. The COPI/COPII machinery recycles SNAREs for reuse [Xu et al. 2017].

**Evidence:** Skeffington et al. 2023; Brownlee et al. 2015; Cui et al. 2022 (Mol. Biomed. 3)

#### Rab GTPases
Rab GTPases are master regulators of vesicle identity and targeting. Different Rabs mark distinct vesicle populations (e.g., Rab1 for ER-to-Golgi, Rab6 for intra-Golgi, Rab8/Rab11 for exocytosis). The *G. huxleyi* genome encodes an expanded Rab family. Specific Rabs are likely required for CV biogenesis, maturation, and exocytosis, though their individual assignments remain to be determined experimentally.

**Evidence:** Brownlee et al. 2015; Das & Guo 2011 (Trends Cell Biol. 21:383)

#### COPI and COPII coat proteins
COPI vesicles mediate retrograde Golgi transport and intra-Golgi recycling; COPII vesicles mediate ER-to-Golgi anterograde transport. Both are required for delivery of organic matrix components and membrane lipids to the growing CV. The COG (Conserved Oligomeric Golgi) tethering complex coordinates COPI vesicle targeting [Blackburn et al. 2019].

**Evidence:** Taylor et al. 2022 (FEBS Lett. 597); Blackburn et al. 2019 (FEBS Lett. 593:2466)

#### Clathrin and adaptor proteins
Clathrin-coated vesicles mediate endocytic recycling and post-Golgi sorting. They may be involved in retrieval of CV membrane components after coccolith exocytosis.

#### Actin, myosin, and kinesin (cytoskeletal motors)
The CV is transported along cytoskeletal tracks to the cell periphery for exocytosis. Actin-myosin and microtubule-kinesin systems are both implicated. Brownlee et al. (2015) noted that cytoskeletal organization is a key regulator of coccolith production rate.

**Evidence:** Brownlee et al. 2015; Taylor et al. 2007; Skeffington et al. 2023

---

## Category 6: Signaling and Gene Control (1,563 proteins)

### Biological rationale
Calcification is tightly regulated by environmental signals (light, nutrients, CO₂, Ca²⁺ availability) and is cell-cycle gated (occurring only in G1 phase [Müller et al. 2008]). This requires signal transduction pathways that sense environmental conditions and translate them into transcriptional and post-translational regulation of the calcification machinery. Key second messengers include Ca²⁺ (sensed by CDPKs and calmodulin), phosphoinositides (PI-PLC pathway), and cAMP.

### Key protein families

#### 14-3-3 proteins (25 entries)
14-3-3 proteins are dimeric phosphoserine/phosphothreonine-binding scaffold proteins that regulate diverse signaling pathways. They are among the most abundant proteins in the *G. huxleyi* proteome [Jones et al. 2013; Nam et al. 2019] and are differentially expressed under ocean acidification. Their specific targets in coccolithophore calcification signaling are not yet fully characterized, but they likely regulate kinase cascades and ion transporter activity.

**Evidence:** Jones et al. 2013 (PLoS ONE 8:e61868); Nam et al. 2019

#### Phospholipase C (PI-PLC)
Nam et al. (2020) demonstrated that phosphatidylinositol-specific phospholipase C (PI-PLC) is associated with calcium-induced biomineralization in *E. huxleyi*. Reducing [Ca²⁺] suppressed PI-PLC activity and coccolith production, while PI-PLC inhibitors blocked calcification. PI-PLC cleaves PIP₂ to generate IP₃ (which releases Ca²⁺ from intracellular stores) and DAG (which activates PKC). This places PI-PLC at the apex of a Ca²⁺-signaling cascade that controls CV loading.

**Evidence:** Nam et al. 2020 (Microorganisms 8:1389)

#### Calcium-dependent protein kinases (CDPKs)
CDPKs are plant/algae-specific kinases that are directly activated by Ca²⁺ binding to their calmodulin-like domain (no separate calmodulin required). They are the primary transducers of Ca²⁺ signals in algae. Several CDPKs are upregulated in calcifying *E. huxleyi* cells [Quinn et al. 2006; Skeffington et al. 2023] and likely phosphorylate ion transporters, cytoskeletal proteins, and transcription factors to coordinate calcification.

**Evidence:** Quinn et al. 2006; Skeffington et al. 2023; Nam et al. 2019

#### MAP kinases (MAPKs)
Mitogen-activated protein kinases transduce environmental stress signals (CO₂, pH, nutrient limitation) into transcriptional responses. MAPK cascades are implicated in the adaptive response of *E. huxleyi* to ocean acidification [Lohbeck et al. 2014; Alexander et al. 2020].

**Evidence:** Lohbeck et al. 2014 (Proc. R. Soc. B 281); Alexander et al. 2020 (Environ. Microbiol.)

#### SAM-domain proteins
SAM (Sterile Alpha Motif) domains mediate protein-protein interactions in signaling complexes. Several SAM-domain proteins are enriched in calcifying *E. huxleyi* cells [Skeffington et al. 2023] and may scaffold signaling complexes at the CV membrane.

#### Transcription factors
Calcification is transcriptionally regulated, with distinct gene expression programs in calcifying diploid vs. non-calcifying haploid cells [Rokitta et al. 2011; Quinn et al. 2006]. Key transcription factor families represented include bZIP, WRKY, MYB, and zinc-finger proteins. The *G. huxleyi* genome encodes an expanded transcription factor repertoire compared to non-calcifying haptophytes.

**Evidence:** Rokitta et al. 2011; Quinn et al. 2006; Skeffington et al. 2023

---

## Summary Table

| Category | File | Proteins | Key protein families | Primary evidence |
|---|---|---|---|---|
| 1. Inorganic carbon acquisition | cat1_inorganic_carbon_acquisition.fasta | 182 | Carbonic anhydrases (α/β/γ/δ/ζ), SLC4/SLC26 bicarbonate transporters, aquaporins | Soto et al. 2006; Mackinder et al. 2011; Zhang et al. 2021 |
| 2. Calcium delivery & pH homeostasis | cat2_calcium_delivery_pH_homeostasis.fasta | 1,437 | V-ATPase (74 subunits), CAX Ca²⁺/H⁺ exchangers (126), P-type Ca²⁺-ATPases, calmodulin, EF-hand proteins | Araki & González 1998; Mackinder et al. 2011; Sviben et al. 2016; Triccas et al. 2025 |
| 3. Organic matrix & crystal templating | cat3_organic_matrix_crystal_templating.fasta | 707 | GPA (Q9ZTY0, Q3ZS30, R1G7L2), CSAP-1/2, MAM/fibronectin domains, lectins, TPR repeats, cellulose synthase | Corstjens et al. 1998; Skeffington et al. 2023; Dedman et al. 2024; Henriksen et al. 2004 |
| 4. Polysaccharide biosynthesis & remodeling | cat4_polysaccharide_biosynthesis_remodeling.fasta | 2,901 | Carbohydrate sulfotransferases (580), glycosyltransferases (1,020), glycoside hydrolases, UDP-sugar enzymes | Borman et al. 1987; Walker et al. 2018; Kayano & Shiraiwa 2009 |
| 5. Vesicle biogenesis & trafficking | cat5_vesicle_biogenesis_trafficking.fasta | 1,962 | Dynamins (58), SNAREs/syntaxins, Rab GTPases, clathrin, COPI/COPII, actin/myosin/kinesin | Brownlee et al. 2015; Taylor et al. 2007; Skeffington et al. 2023 |
| 6. Signaling & gene control | cat6_signaling_gene_control.fasta | 1,563 | 14-3-3 proteins (25), PI-PLC, CDPKs, MAP kinases, SAM-domain proteins, transcription factors | Nam et al. 2020; Jones et al. 2013; Quinn et al. 2006; Rokitta et al. 2011 |
| **Total** | | **8,752** | | |

---

## Full Reference List

### Primary coccolithophore calcification studies

1. **Skeffington et al. (2023)** A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores. *Nature Communications* 14. https://doi.org/10.1038/s41467-023-39336-1

2. **Dedman et al. (2024)** Exploring proteins within the coccolith matrix. *Scientific Reports* 14. https://doi.org/10.1038/s41598-024-83052-9

3. **Mackinder et al. (2011)** Expression of biomineralization-related ion transport genes in *Emiliania huxleyi*. *Environmental Microbiology* 13:3250–3265. https://doi.org/10.1111/j.1462-2920.2011.02561.x

4. **Mackinder et al. (2010)** Molecular mechanisms underlying calcification in coccolithophores. *Geomicrobiology Journal* 27:585–595. https://doi.org/10.1080/01490451003703014

5. **Quinn et al. (2006)** cDNA microarrays as a tool for identification of biomineralization proteins in the coccolithophorid *Emiliania huxleyi* (Haptophyta). *Applied and Environmental Microbiology* 72:5512–5526. https://doi.org/10.1128/aem.00343-06

6. **Nam et al. (2019)** De novo transcriptome profile of coccolithophorid alga *Emiliania huxleyi* CCMP371 at different calcium concentrations with proteome analysis. *PLoS ONE* 14:e0221938. https://doi.org/10.1371/journal.pone.0221938

7. **Jones et al. (2013)** Responses of the *Emiliania huxleyi* proteome to ocean acidification. *PLoS ONE* 8:e61868. https://doi.org/10.1371/journal.pone.0061868

8. **Paasche (2001)** A review of the coccolithophorid *Emiliania huxleyi* (Prymnesiophyceae), with particular reference to growth, coccolith formation, and calcification-photosynthesis interactions. *Phycologia* 40:503–529. https://doi.org/10.2216/i0031-8884-40-6-503.1

9. **Brownlee et al. (2015)** Coccolithophore biomineralization: new questions, new answers. *Seminars in Cell & Developmental Biology* 46:11–16. https://doi.org/10.1016/j.semcdb.2015.10.027

10. **Marsh (2003)** Regulation of CaCO₃ formation in coccolithophores. *Comparative Biochemistry and Physiology B* 136:743–754. https://doi.org/10.1016/s1096-4959(03)00180-5

11. **Rokitta et al. (2011)** Transcriptome analyses reveal differential gene expression patterns between the life-cycle stages of *Emiliania huxleyi* (Haptophyta). *Journal of Phycology* 47. https://doi.org/10.1111/j.1529-8817.2011.01014.x

12. **Wheeler et al. (2023)** *Gephyrocapsa huxleyi* (*Emiliania huxleyi*) as a model system for coccolithophore biology. *Journal of Phycology* 59:1123–1129. https://doi.org/10.1111/jpy.13404

### Category 1 — Inorganic carbon acquisition

13. **Soto et al. (2006)** Identification and preliminary characterization of two cDNAs encoding unique carbonic anhydrases from the marine alga *Emiliania huxleyi*. *Applied and Environmental Microbiology* 72:5500–5511. https://doi.org/10.1128/aem.00237-06

14. **Zhang et al. (2021)** An isotope label method for empirical detection of carbonic anhydrase in the calcification pathway of the coccolithophore *Emiliania huxleyi*. *Geochimica et Cosmochimica Acta* 292:78–93. https://doi.org/10.1016/j.gca.2020.09.008

15. **Richier et al. (2010)** Response of the calcifying coccolithophore *Emiliania huxleyi* to low pH/high pCO₂: from physiology to molecular level. *Marine Biology* 158:551–560. https://doi.org/10.1007/s00227-010-1580-8

16. **Herfort et al. (2002)** Acquisition and use of bicarbonate by *Emiliania huxleyi*. *New Phytologist* 156:427–436. https://doi.org/10.1046/j.1469-8137.2002.00523.x

17. **Grubb et al. (2024)** Calcification increases carbon supply, photosynthesis, and growth in a globally distributed coccolithophore. *Limnology and Oceanography* 69. https://doi.org/10.1002/lno.12656

### Category 2 — Calcium delivery and pH homeostasis

18. **Araki & González (1998)** V- and P-type Ca²⁺-stimulated ATPases in a calcifying strain of *Pleurochrysis* sp. (Haptophyceae). *Journal of Phycology* 34. https://doi.org/10.1046/j.1529-8817.1998.340079.x

19. **González & Read (2005)** Cell biology, biochemistry and genomics of coccolithophore biomineralization. *MRS Proceedings* 873:K4.4. https://doi.org/10.1557/proc-873-k4.4

20. **Sviben et al. (2016)** A vacuole-like compartment concentrates a disordered calcium phase in a key coccolithophorid alga. *Nature Communications* 7:11228. https://doi.org/10.1038/ncomms11228

21. **Triccas et al. (2025)** Dynamic change of calcium-rich compartments during coccolithophore biomineralization. *Science Advances* 11. https://doi.org/10.1126/sciadv.adv0618

22. **von Dassow (2022)** Voltage-gated proton channels explain coccolithophore sensitivity to ocean acidification. *PNAS* 119. https://doi.org/10.1073/pnas.2206426119

23. **Meyer & Taylor (2025)** A comparison of calcification mechanisms in haploid and diploid cells of the coccolithophore *Calcidiscus leptoporus*. *Journal of Phycology* 61:466–484. https://doi.org/10.1111/jpy.70006

### Category 3 — Organic matrix and crystal templating

24. **Corstjens et al. (1998)** GPA, a calcium-binding protein in the coccolithophorid *Emiliania huxleyi* (Prymnesiophyceae). *Journal of Phycology* 34:622. https://doi.org/10.1046/j.1529-8817.1998.340622.x

25. **Henriksen et al. (2004)** Biological control on calcite crystallization: AFM investigation of coccolith polysaccharide function. *American Mineralogist* 89:1709–1716. https://doi.org/10.2138/am-2004-11-1217

26. **Walker et al. (2018)** Polymorph selectivity of coccolith-associated polysaccharides from *Gephyrocapsa oceanica* on calcium carbonate formation in vitro. *Advanced Functional Materials* 29. https://doi.org/10.1002/adfm.201807168

27. **Marzec et al. (2019)** Three-dimensional architecture and surface functionality of coccolith base plates. *Journal of Structural Biology*. https://doi.org/10.1016/j.jsb.2019.08.007

28. **Taylor et al. (2007)** Dynamics of formation and secretion of heterococcoliths by *Coccolithus pelagicus* ssp. *braarudii*. *European Journal of Phycology* 42:125–136. https://doi.org/10.1080/09670260601159346

29. **Ozaki et al. (2007)** A novel highly acidic polysaccharide with inhibitory activity on calcification from the calcified scale "coccolith" of a coccolithophorid alga, *Pleurochrysis haptonemofera*. *Biochemical and Biophysical Research Communications* 357:1172–1176. https://doi.org/10.1016/j.bbrc.2007.04.078

30. **de Jong et al. (1979)** Biocalcification by the marine alga *Emiliania huxleyi* (Lohmann) Kamptner. *European Journal of Biochemistry* 99:559–567. https://doi.org/10.1111/j.1432-1033.1979.tb13288.x

31. **Borman et al. (1987)** Coccolith-associated polysaccharides from cells of *Emiliania huxleyi* (Haptophyceae). *Journal of Phycology* 23. https://doi.org/10.1111/j.1529-8817.1987.tb04433.x

### Category 4 — Polysaccharide biosynthesis and remodeling

32. **Kayano & Shiraiwa (2009)** Physiological regulation of coccolith polysaccharide production by phosphate availability in the coccolithophorid *Emiliania huxleyi*. *Plant and Cell Physiology* 50:1522–1531. https://doi.org/10.1093/pcp/pcp097

### Category 5 — Vesicle biogenesis and trafficking

33. **Blackburn et al. (2019)** Maintaining order: COG complex controls Golgi trafficking, processing, and sorting. *FEBS Letters* 593:2466–2487. https://doi.org/10.1002/1873-3468.13570

34. **Das & Guo (2011)** Rabs and the exocyst in ciliogenesis, tubulogenesis and beyond. *Trends in Cell Biology* 21:383–386. https://doi.org/10.1016/j.tcb.2011.03.006

### Category 6 — Signaling and gene control

35. **Nam et al. (2020)** Association of phosphatidylinositol-specific phospholipase C with calcium-induced biomineralization in the coccolithophore *Emiliania huxleyi*. *Microorganisms* 8:1389. https://doi.org/10.3390/microorganisms8091389

36. **Lohbeck et al. (2014)** Gene expression changes in the coccolithophore *Emiliania huxleyi* after 500 generations of selection to ocean acidification. *Proceedings of the Royal Society B* 281. https://doi.org/10.1098/rspb.2014.0003

37. **Alexander et al. (2020)** Transcriptional response of *Emiliania huxleyi* under changing nutrient environments in the North Pacific Subtropical Gyre. *Environmental Microbiology*. https://doi.org/10.1111/1462-2920.14942

38. **Müller et al. (2008)** Influence of cell cycle phase on calcification in the coccolithophore *Emiliania huxleyi*. *Limnology and Oceanography* 53. https://doi.org/10.4319/lo.2008.53.2.0506

### General coccolithophore biology and ecology

39. **Walker et al. (2018)** The requirement for calcification differs between ecologically important coccolithophore species. *New Phytologist* 220:147–162. https://doi.org/10.1111/nph.15272

40. **Beardall & Raven (2013)** Calcification and ocean acidification: new insights from the coccolithophore *Emiliania huxleyi*. *New Phytologist* 199:1–3. https://doi.org/10.1111/nph.12297

41. **Yin et al. (2018)** Formation and mosaicity of coccolith segment calcite of the marine algae *Emiliania huxleyi*. *Journal of Phycology* 54. https://doi.org/10.1111/jpy.12604

42. **Gussone et al. (2006)** Cellular calcium pathways and isotope fractionation in *Emiliania huxleyi*. *Geology* 34:625–628. https://doi.org/10.1130/g22733.1

---

## Notes on Data Provenance

- All sequences retrieved from UniProt REST API (https://rest.uniprot.org/uniprotkb/stream) on 2026-03-26
- Taxonomy scope: Isochrysidales (taxon:73020) + Coccolithales (taxon:418917) + *Chrysotila carterae* (taxon:13221) + *Coccolithus braarudii* (taxon:221442)
- Non-calcifying relatives excluded: *Isochrysis galbana* (taxon:37099, 351440), *Tisochrysis lutea* (taxon:1321669)
- Cross-category duplicates (115 proteins) resolved by priority: Cat1 > Cat2 > Cat3 > Cat4 > Cat5 > Cat6
- GPA proteins (Q9ZTY0, Q3ZS30, R1G7L2) added manually to Cat3 after verification; they lack UniProt recommended names and were missed by automated name-based queries
- CSAP proteins (F7IX65, F1SWF0) confirmed present in Cat3 via accession-based search
