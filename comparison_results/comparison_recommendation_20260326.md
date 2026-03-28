# Coccolithophore Calcification Protein Set Comparison

Date: 2026-03-26

## Compared outputs

- `uniprot_coccolithophore_calcification_20260326/`
- `calc_protein_retrieval/Biomni_lab_output/run_2/`
- `calc_protein_retrieval/deer_flow_output/run_1/`

## Key differences

- The `run_2` notebook used taxonomy-ID queries plus explicit exclusions for `Isochrysis galbana` and `Tisochrysis lutea`, then deduplicated proteins into one primary category.
- The `run_2` notebook did not use an `active:true` UniProt filter, so it did not explicitly exclude entries scheduled for removal.
- The `uniprot_coccolithophore_calcification_20260326` retrieval used `active:true`, so it satisfies the requirement to avoid scheduled-for-removal entries.
- `run_2` is much broader in categories 2, 4, 5, and 6, making it useful as a discovery pool but less suitable as a focused calcification set.
- `run_2` manually recovered important matrix proteins that broad name queries can miss, especially `F7IX65` and `F1SWF0` (CSAP-1/2).
- `deer_flow_output/run_1` used a fixed eight-taxon coccolithophore scope and produced both broad category sets and a strict shortlist, but its broad sets are even larger in categories 4, 5, 6, and 7.
- The `deer_flow` strict shortlist is not a clean calcification core set because it is dominated by category-7 ABC transporters and omits key known matrix proteins such as `F7IX65`, `F1SWF0`, `R1G7L2`, `Q3ZS30`, and `Q9ZTY0`.

## Category size comparison

| Category | Active-filtered set | `run_2` set | `deer_flow` broad set |
|---|---:|---:|
| 1. Inorganic carbon | 140 | 182 | 131 |
| 2. Calcium / pH homeostasis | 205 | 1437 | 179 |
| 3. Organic matrix / templating | 292 | 707 | 461 |
| 4. Polysaccharide biosynthesis / remodeling | 290 | 2901 | 1689 |
| 5. Vesicle biogenesis / trafficking | 594 | 1962 | 1636 |
| 6. Signaling / gene control | 597 | 1563 | 5449 |
| 7. Additional ion / mineral homeostasis | - | - | 1240 |

## Overlap summary

| `run_2` FASTA | Shared accessions | Jaccard overlap |
|---|---:|---:|
| `cat1_inorganic_carbon_acquisition.fasta` | 135 | 0.7219 |
| `cat2_calcium_delivery_pH_homeostasis.fasta` | 103 | 0.0669 |
| `cat3_organic_matrix_crystal_templating.fasta` | 12 | 0.0122 |
| `cat4_polysaccharide_biosynthesis_remodeling.fasta` | 152 | 0.0500 |
| `cat5_vesicle_biogenesis_trafficking.fasta` | 408 | 0.1899 |
| `cat6_signaling_gene_control.fasta` | 285 | 0.1520 |

## Recommendation

Use `uniprot_coccolithophore_calcification_20260326` as the primary protein set for calcification-related proteins in coccolithophores.

Reasons:

- It explicitly excludes UniProt entries scheduled for removal.
- Its category definitions are closer to the requested calcification-specific biology.
- Its counts are internally consistent across FASTA headers, manifest rows, and evidence tables.
- It avoids the large category inflation seen in `run_2`, especially for broad membrane-trafficking, signaling, and polysaccharide enzymes.
- It is also more usable than the `deer_flow` outputs, whose broad sets are highly permissive and whose strict shortlist over-collapses onto ABC transporters and misses key matrix proteins.

## Recommended final sets

1. Use the active-filtered category FASTAs as the core set for categories 1, 2, 4, 5, and 6.
2. For category 3, use the active-filtered set plus add the two `run_2`-only CSAP proteins:
   - `F7IX65` (`CSAP-1`)
   - `F1SWF0` (`CSAP-2`)
3. Treat the remainder of `run_2` as an exploratory expansion set, not as the default calcification protein collection.
4. Do not use `deer_flow_output/run_1/coccolith_high_confidence_shortlist_strict_literature_backed.tsv` as the main calcification set.

## `deer_flow_output/run_1` notes

- Broad-set unique accessions: `10776`
- Strict shortlist unique accessions: `903`
- Strict shortlist composition:
  - `666` ABC transporters from category 7
  - `131` category-1 inorganic-carbon proteins
  - `81` category-2 calcium/pH proteins
  - `25` category-6 signaling proteins (`14-3-3`)
- Missing from the shortlist and from `deer_flow` category 3:
  - `F7IX65` (`CSAP-1`)
  - `F1SWF0` (`CSAP-2`)
- Missing from the shortlist even though present in `deer_flow` category 3:
  - `R1G7L2`
  - `Q3ZS30`
  - `Q9ZTY0`

## Important notebook observations from `execution_trace.ipynb`

- The notebook changed scope multiple times before the final output.
- Intermediate totals in the notebook are inconsistent (`8760`, `8749`, final CSV `8752`).
- A failed append step occurred during manual recovery of missed matrix proteins before later regeneration of the category 3 FASTA.
- The final `run_2` files are still useful for hypothesis generation, especially for matrix-associated proteins that lack informative UniProt recommended names.

## Best practical choice

If one set must be chosen, use:

- `uniprot_coccolithophore_calcification_20260326/01_inorganic_carbon_acquisition_and_carbonate_chemistry.fasta`
- `uniprot_coccolithophore_calcification_20260326/02_calcium_delivery_and_proton_pH_homeostasis.fasta`
- `uniprot_coccolithophore_calcification_20260326/04_matrix_polysaccharide_biosynthesis_and_remodeling.fasta`
- `uniprot_coccolithophore_calcification_20260326/05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling.fasta`
- `uniprot_coccolithophore_calcification_20260326/06_signaling_and_gene_control_regulators.fasta`

and for category 3 use:

- `uniprot_coccolithophore_calcification_20260326/03_organic_matrix_crystal_templating_and_adhesion.fasta`
- plus `F7IX65` and `F1SWF0` from `calc_protein_retrieval/Biomni_lab_output/run_2/cat3_organic_matrix_crystal_templating.fasta`
