# Scripts for the final protein sets

These scripts record how the final haptophyte and comparison sets were made in December 2026. They were run step by step, with results checked by hand between steps. They are not a one-command pipeline and have not been rerun from start to finish.

## Before running

Replace three placeholders in the files:

- `PROJECT_DIR`: the folder that holds the category files (the parent of this folder)
- `WORK_DIR`: a scratch folder that holds a copy of this folder's contents
- `ENV_DIR`: the folder that holds the conda environments `pkzilla` (Python with openpyxl) and `bioconda` (DIAMOND, MAFFT, FastTree)

NCBI BLAST+ must also be on the path. Run the scripts from `PROJECT_DIR`, except those in `new/hap/`, which run from `WORK_DIR/new/hap`. They overwrite the output files, so work on a copy. Several check for exact protein counts and stop if the input differs.

Some steps need files that are not in the repository: `go_annotation/`, the UniProt and Swiss-Prot downloads, and copies of the outputs saved between steps (`before_off/`, `before_add/`, `before_merge/`). UniProt changes over time, so a new search may return different proteins.

## Order

Haptophyte set:

1. `load.py`, `aud.py`: read the category files, workbook and annotations
2. `inline_steps/01_blast_all_vs_all.sh`, `inline_steps/02_trees.sh`: check the existing assignments
3. `build.py`: apply 27 corrections and write the table
4. `dedup.py`: remove 422 duplicates
5. `inline_steps/03_remove_offtarget_haptophyte.sh`: remove 27 off-target proteins
6. `inline_steps/04_write_final_fasta.sh`: write the FASTA

Comparison set:

7. `new/fetch.py`: download UniProt annotation; `new/nl.py` loads it
8. `inline_steps/05_diamond_new_set.sh`: compare the new proteins with the haptophyte set and each other
9. `new/assign.py`: assignment rules; `new/write.py`: corrections, duplicate removal and output
10. `new/rmoff.py`: remove 611 off-target proteins

Second haptophyte search:

11. `new/hap/get.py`: search UniProt by family marker
12. `inline_steps/06_swissprot_database.sh`, `inline_steps/07_match_candidates.sh`: compare with Swiss-Prot
13. `new/hap/cand.py`: grade the candidates and write `haptophyte_candidates.tsv`
14. `new/add.py`: add the 39 strong *E. huxleyi* proteins

Filtering and merging:

15. `inline_steps/08_new_only_vs_ehuxleyi.sh`, `inline_steps/09_ehuxleyi_vs_swissprot.sh`: test the 22 subcategories found only in the comparison set
16. `inline_steps/10_filter_comparison_set.sh`: leave out 16 of them
17. `inline_steps/11_add_alkaline_phosphatase.sh`: add A0A0D3JRC3 to the candidates
18. `inline_steps/12_subcategory_similarity.sh`, `inline_steps/13_small_groups_vs_swissprot.sh`: review possible merges
19. `inline_steps/14_merge_subcategories.sh`, `inline_steps/15_relabel_candidates.sh`: apply the three merges

The other files are one-off checks and summaries. `new/hap.py` counts proteins by domain label alone, so its counts are too high for channel families; use the graded candidates instead. Some inline steps also contain the text of a script that is stored here as a file.
