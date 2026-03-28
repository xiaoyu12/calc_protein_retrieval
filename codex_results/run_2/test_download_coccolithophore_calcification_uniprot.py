import unittest

from download_coccolithophore_calcification_uniprot import (
    CATEGORY_DEFINITIONS,
    build_category_query,
    build_references_and_evidence_rows,
    build_taxon_clause,
    is_target_coccolithophore,
    merge_category_hits,
    render_references_markdown,
)


class TestDownloadCoccolithophoreCalcificationUniProt(unittest.TestCase):
    def test_build_taxon_clause_contains_key_coccolithophore_taxa(self):
        clause = build_taxon_clause()
        self.assertIn('organism_name:"Emiliania huxleyi"', clause)
        self.assertIn('organism_name:"Gephyrocapsa huxleyi"', clause)
        self.assertIn('organism_name:"Gephyrocapsa oceanica"', clause)
        self.assertIn("organism_name:Pleurochrysis", clause)
        self.assertIn("organism_name:Syracosphaera", clause)

    def test_build_category_query_combines_taxa_and_fragment(self):
        category = CATEGORY_DEFINITIONS[0]
        subquery = category["subqueries"][0]
        query = build_category_query(category, subquery)
        self.assertIn('"carbonic anhydrase"', query)
        self.assertIn('organism_name:"Emiliania huxleyi"', query)
        self.assertIn("active:true", query)
        self.assertTrue(query.startswith("("))
        self.assertIn(" AND ", query)

    def test_merge_category_hits_deduplicates_and_accumulates_subqueries(self):
        category = CATEGORY_DEFINITIONS[0]
        merged = merge_category_hits(
            category,
            [
                {
                    "accession": "A0A123",
                    "entry_name": "TEST_ENTRY",
                    "protein_name": "Carbonic anhydrase",
                    "gene_names": "CA1",
                    "organism": "Emiliania huxleyi",
                    "organism_id": "2903",
                    "reviewed": "unreviewed",
                    "annotation_score": "3",
                    "length": "287",
                    "matched_subquery": "carbonic_anhydrase",
                    "matched_query": '"carbonic anhydrase" OR "carbonate dehydratase"',
                },
                {
                    "accession": "A0A123",
                    "entry_name": "TEST_ENTRY",
                    "protein_name": "Carbonic anhydrase",
                    "gene_names": "CA1",
                    "organism": "Emiliania huxleyi",
                    "organism_id": "2903",
                    "reviewed": "unreviewed",
                    "annotation_score": "3",
                    "length": "287",
                    "matched_subquery": "bicarbonate_transport",
                    "matched_query": '"bicarbonate transporter" OR SLC4 OR "anion exchanger"',
                },
            ],
        )

        self.assertEqual(len(merged), 1)
        record = merged[0]
        self.assertEqual(record["accession"], "A0A123")
        self.assertEqual(
            record["matched_subqueries"],
            "bicarbonate_transport;carbonic_anhydrase",
        )
        self.assertEqual(record["category_slug"], category["slug"])

    def test_render_references_markdown_mentions_key_primary_sources(self):
        markdown = render_references_markdown()
        self.assertIn("Skeffington", markdown)
        self.assertIn("MacKinder", markdown)
        self.assertIn("Taylor", markdown)
        self.assertIn("10.1038/s41467-023-39336-1", markdown)
        self.assertIn("UniProt retrieval strategy", markdown)

    def test_build_references_and_evidence_rows_expands_reference_metadata(self):
        rows = build_references_and_evidence_rows(
            [
                {
                    "category_slug": CATEGORY_DEFINITIONS[0]["slug"],
                    "category_label": CATEGORY_DEFINITIONS[0]["label"],
                    "accession": "A0A123",
                    "entry_name": "TEST_ENTRY",
                    "protein_name": "Carbonic anhydrase",
                    "gene_names": "CA1",
                    "organism": "Emiliania huxleyi",
                    "organism_id": "2903",
                    "reviewed": "unreviewed",
                    "annotation_score": "3",
                    "length": "287",
                    "matched_subqueries": "carbonic_anhydrase",
                    "matched_queries": 'protein_name:"carbonic anhydrase"',
                    "evidence_tiers": "direct",
                    "evidence_refs": "10.1038/s41467-023-39336-1;10.1111/j.1462-2920.2011.02561.x",
                }
            ]
        )

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["accession"], "A0A123")
        self.assertIn("Skeffington", rows[0]["reference_citations"])
        self.assertIn("MacKinder", rows[0]["reference_citations"])
        self.assertIn("proteomic and genomic investigation", rows[0]["reference_titles"])

    def test_is_target_coccolithophore_excludes_hosts_associated_records(self):
        self.assertTrue(is_target_coccolithophore("Emiliania huxleyi (strain CCMP1516)"))
        self.assertTrue(is_target_coccolithophore("Coccolithus braarudii"))
        self.assertFalse(
            is_target_coccolithophore(
                "Emiliania huxleyi virus 86 (isolate United Kingdom/English Channel/1999)"
            )
        )
        self.assertFalse(
            is_target_coccolithophore(
                "cyanobacterium endosymbiont of Braarudosphaera bigelowii"
            )
        )


if __name__ == "__main__":
    unittest.main()
