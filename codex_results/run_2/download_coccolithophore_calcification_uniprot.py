#!/usr/bin/env python3
"""Download coccolithophore calcification-related proteins from UniProt."""

from __future__ import annotations

import argparse
import csv
import io
import re
import sys
import textwrap
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable


UNIPROT_SEARCH_URL = "https://rest.uniprot.org/uniprotkb/search"
UNIPROT_PAGE_SIZE = 500
UNIPROT_TIMEOUT_SECONDS = 60
UNIPROT_FIELDS = [
    "accession",
    "id",
    "protein_name",
    "gene_names",
    "organism_name",
    "organism_id",
    "reviewed",
    "length",
    "annotation_score",
]
USER_AGENT = "OrthoFinder-coccolithophore-calcification-fetcher/1.0"
NEXT_LINK_RE = re.compile(r"<([^>]+)>;\s*rel=\"next\"")

COCCOLITHOPHORE_ORGANISM_TERMS = [
    'organism_name:"Emiliania huxleyi"',
    'organism_name:"Gephyrocapsa huxleyi"',
    'organism_name:"Gephyrocapsa oceanica"',
    'organism_name:"Coccolithus braarudii"',
    'organism_name:"Coccolithus pelagicus"',
    'organism_name:"Calcidiscus leptoporus"',
    'organism_name:"Pleurochrysis carterae"',
    'organism_name:"Ochrosphaera neapolitana"',
    'organism_name:"Scyphosphaera apsteinii"',
    "organism_name:Pleurochrysis",
    "organism_name:Gephyrocapsa",
    "organism_name:Coccolithus",
    "organism_name:Calcidiscus",
    "organism_name:Scyphosphaera",
    "organism_name:Ochrosphaera",
    "organism_name:Helicosphaera",
    "organism_name:Syracosphaera",
    "organism_name:Braarudosphaera",
    "organism_name:Reticulofenestra",
    "organism_name:Umbilicosphaera",
    "organism_name:Umbellosphaera",
    "organism_name:Pontosphaera",
    "organism_name:Rhabdosphaera",
    "organism_name:Florisphaera",
    "organism_name:Alisphaera",
    "organism_name:Calyptrosphaera",
    "organism_name:Coronosphaera",
    "organism_name:Acanthoica",
    "organism_name:Michaelsarsia",
    "organism_name:Cruciplacolithus",
    "organism_name:Gladiolithus",
    "organism_name:Chrysotila",
    "organism_name:Hymenomonas",
]

COCCOLITHOPHORE_GENERA = {
    "Acanthoica",
    "Alisphaera",
    "Braarudosphaera",
    "Calcidiscus",
    "Calyptrosphaera",
    "Chrysotila",
    "Coccolithus",
    "Coronosphaera",
    "Cruciplacolithus",
    "Emiliania",
    "Florisphaera",
    "Gephyrocapsa",
    "Gladiolithus",
    "Helicosphaera",
    "Hymenomonas",
    "Michaelsarsia",
    "Ochrosphaera",
    "Pleurochrysis",
    "Pontosphaera",
    "Reticulofenestra",
    "Rhabdosphaera",
    "Scyphosphaera",
    "Syracosphaera",
    "Umbellosphaera",
    "Umbilicosphaera",
}

CATEGORY_DEFINITIONS = [
    {
        "slug": "01_inorganic_carbon_acquisition_and_carbonate_chemistry",
        "label": "Inorganic-carbon acquisition and carbonate chemistry",
        "subqueries": [
            {
                "label": "carbonic_anhydrase",
                "query": (
                    'protein_name:"carbonic anhydrase" OR '
                    'protein_name:"carbonate dehydratase"'
                ),
                "evidence_tier": "direct",
                "evidence_refs": "10.1038/s41467-023-39336-1;10.1128/AEM.00343-06",
            },
            {
                "label": "bicarbonate_transport",
                "query": (
                    'protein_name:"bicarbonate transporter" OR '
                    'protein_name:"bicarbonate transport" OR '
                    'protein_name:"HCO3 transporter" OR '
                    'protein_name:"anion exchanger" OR '
                    'protein_name:"solute carrier family 4" OR gene:SLC4'
                ),
                "evidence_tier": "direct",
                "evidence_refs": "10.1111/j.1462-2920.2011.02561.x;10.1038/s41467-023-39336-1",
            },
        ],
    },
    {
        "slug": "02_calcium_delivery_and_proton_pH_homeostasis",
        "label": "Calcium delivery and proton / pH homeostasis",
        "subqueries": [
            {
                "label": "calcium_transporters_and_atpases",
                "query": (
                    'protein_name:"calcium ATPase" OR '
                    'protein_name:"Ca2+-transporting ATPase" OR '
                    'protein_name:"calcium-transporting ATPase" OR '
                    '((protein_name:"P-type ATPase" OR '
                    'protein_name:"cation-transporting P-type ATPase") AND calcium) OR '
                    'protein_name:"calcium transporter" OR gene:CAX OR '
                    'protein_name:"Ca2+/H+ exchanger" OR '
                    'protein_name:"calcium/hydrogen exchanger" OR '
                    'protein_name:"calcium/proton exchanger"'
                ),
                "evidence_tier": "direct",
                "evidence_refs": "10.1111/j.1462-2920.2011.02561.x",
            },
            {
                "label": "na_ca_exchangers",
                "query": (
                    'protein_name:"sodium/calcium exchanger" OR '
                    'protein_name:"Na+/Ca2+ exchanger" OR '
                    'protein_name:"solute carrier family 24" OR gene:SLC24'
                ),
                "evidence_tier": "strong",
                "evidence_refs": "10.1038/s41467-023-39336-1",
            },
            {
                "label": "vatpase_and_proton_pumps",
                "query": (
                    'protein_name:"V-type ATPase" OR '
                    'protein_name:"vacuolar ATPase" OR '
                    'protein_name:"vacuolar H+-ATPase"'
                ),
                "evidence_tier": "direct",
                "evidence_refs": "10.1111/j.1462-2920.2011.02561.x;10.1038/s41467-023-39336-1",
            },
            {
                "label": "hv1_proton_channel",
                "query": (
                    'gene:Hv1 OR gene:HVCN1 OR '
                    'protein_name:"proton channel" OR '
                    'protein_name:"voltage-gated proton channel"'
                ),
                "evidence_tier": "direct",
                "evidence_refs": "10.1371/journal.pbio.1001085",
            },
        ],
    },
    {
        "slug": "03_organic_matrix_crystal_templating_and_adhesion",
        "label": "Organic matrix / crystal templating / adhesion proteins",
        "subqueries": [
            {
                "label": "acidic_matrix_and_gpa",
                "query": (
                    'gene:GPA OR protein_name:"acidic protein" OR '
                    'protein_name:"coccolith-associated protein" OR '
                    'protein_name:"coccolith associated protein" OR '
                    'protein_name:"coccolith matrix"'
                ),
                "evidence_tier": "direct",
                "evidence_refs": "10.1111/j.1462-2920.2011.02561.x;10.1128/AEM.00343-06",
            },
            {
                "label": "adhesion_and_templating_domains",
                "query": (
                    '((protein_name:lectin OR protein_name:Sel1 OR '
                    'protein_name:fibronectin OR protein_name:"MAM domain" OR '
                    'protein_name:fasciclin) '
                    'AND (secreted OR extracellular OR adhesive OR matrix OR coccolith))'
                ),
                "evidence_tier": "inferential",
                "evidence_refs": "10.1038/s41598-024-83052-9",
            },
            {
                "label": "pentapeptide_repeat_matrix_candidates",
                "query": 'protein_name:"pentapeptide repeat"',
                "evidence_tier": "strong",
                "evidence_refs": "10.1038/s41467-023-39336-1;10.1038/s41598-024-83052-9",
            },
        ],
    },
    {
        "slug": "04_matrix_polysaccharide_biosynthesis_and_remodeling",
        "label": "Matrix-polysaccharide biosynthesis and remodeling",
        "subqueries": [
            {
                "label": "glycosyltransferases_and_sulfotransferases",
                "query": (
                    '((protein_name:"glycosyltransferase" OR '
                    'protein_name:"sulfotransferase" OR '
                    'protein_name:"polysaccharide synthase") AND (polysaccharide OR glycan OR '
                    'sulfated OR secreted OR extracellular OR coccolith OR matrix))'
                ),
                "evidence_tier": "direct",
                "evidence_refs": "10.1093/pcp/pcp097;10.1038/s41467-023-39336-1",
            },
            {
                "label": "glycan_processing_and_remodeling",
                "query": (
                    '((protein_name:"glycoside hydrolase" OR '
                    'protein_name:"glycosyl hydrolase" OR protein_name:sulfatase OR '
                    'protein_name:arabinofuranosidase) AND (polysaccharide OR glycan OR secreted OR '
                    'extracellular OR coccolith OR matrix))'
                ),
                "evidence_tier": "strong",
                "evidence_refs": "10.1038/s41598-024-83052-9",
            },
        ],
    },
    {
        "slug": "05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling",
        "label": "Coccolith-vesicle biogenesis, trafficking, and membrane remodeling",
        "subqueries": [
            {
                "label": "snare_rab_and_ap2",
                "query": (
                    'protein_name:SNARE OR protein_name:syntaxin OR '
                    'protein_name:synaptobrevin OR protein_name:Rab OR '
                    'protein_name:RabGAP OR protein_name:"AP-2" OR '
                    'protein_name:"adaptor protein complex" OR '
                    'protein_name:adaptin'
                ),
                "evidence_tier": "direct",
                "evidence_refs": "10.1128/AEM.00343-06;10.1038/s41467-023-39336-1",
            },
            {
                "label": "coat_and_exocytosis_factors",
                "query": (
                    'protein_name:clathrin OR protein_name:coatomer OR '
                    'protein_name:COPI OR protein_name:COPII OR '
                    'protein_name:exocyst OR protein_name:dynamin OR '
                    'protein_name:"vesicle trafficking" OR '
                    'protein_name:exocytosis OR protein_name:endocytosis'
                ),
                "evidence_tier": "strong",
                "evidence_refs": "10.1038/s41467-023-39336-1",
            },
            {
                "label": "cytoskeleton_linked_trafficking",
                "query": (
                    '(protein_name:myosin OR protein_name:kinesin) AND '
                    '(vesicle OR trafficking OR exocytosis)'
                ),
                "evidence_tier": "strong",
                "evidence_refs": "10.1038/s41467-023-39336-1;10.1128/AEM.00343-06",
            },
        ],
    },
    {
        "slug": "06_signaling_and_gene_control_regulators",
        "label": "Signaling and gene-control regulators",
        "subqueries": [
            {
                "label": "phospholipase_c_and_14_3_3",
                "query": 'protein_name:"phospholipase C" OR protein_name:"14-3-3"',
                "evidence_tier": "direct",
                "evidence_refs": "10.3390/microorganisms8091389;10.1038/s41598-024-83052-9",
            },
            {
                "label": "kinases_and_sam_regulators",
                "query": (
                    '((protein_name:"serine/threonine kinase" AND receptor) OR '
                    'protein_name:"receptor-like kinase" OR '
                    'protein_name:"calcium-dependent protein kinase" OR '
                    '(protein_name:"SAM domain" AND (signaling OR receptor)))'
                ),
                "evidence_tier": "strong",
                "evidence_refs": "10.1038/s41467-023-39336-1;10.1038/s41598-024-83052-9",
            },
            {
                "label": "calcium_sensors_and_transcriptional_regulators",
                "query": (
                    'protein_name:calmodulin OR protein_name:calcineurin OR '
                    'protein_name:"calmodulin-binding" OR '
                    '((protein_name:"EF-hand" OR protein_name:"calcium sensor") AND '
                    '(regulator OR signaling OR kinase OR phosphatase)) OR '
                    '(protein_name:"transcription factor" AND (calcium '
                    'OR biomineralization OR coccolith))'
                ),
                "evidence_tier": "inferential",
                "evidence_refs": "10.1038/s41467-023-39336-1",
            },
        ],
    },
]

LITERATURE_REFERENCES = [
    {
        "authors": "Skeffington A, Fischer A, Sviben S, et al.",
        "year": "2023",
        "title": "A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores",
        "journal": "Nature Communications 14:3749",
        "doi": "10.1038/s41467-023-39336-1",
        "categories": "1, 2, 3, 5, 6",
        "summary": "Proteome/genome study in G. huxleyi highlighting bicarbonate transporter, beta-carbonic anhydrase, ion transport, vesicle trafficking, and candidate coccolith proteins.",
    },
    {
        "authors": "MacKinder LCM, Wheeler G, Schroeder D, von Dassow P, Riebesell U, Brownlee C",
        "year": "2011",
        "title": "Expression of biomineralization-related ion transport genes in Emiliania huxleyi",
        "journal": "Environmental Microbiology 13(12):3250-3265",
        "doi": "10.1111/j.1462-2920.2011.02561.x",
        "categories": "1, 2, 3",
        "summary": "qRT-PCR evidence linking a putative SLC4 bicarbonate transporter, a CAX-family exchanger, V-ATPase, and GPA-associated responses to calcification.",
    },
    {
        "authors": "Taylor AR, Chrachri A, Wheeler G, Goddard H, Brownlee C",
        "year": "2011",
        "title": "A voltage-gated H+ channel underlying pH homeostasis in calcifying coccolithophores",
        "journal": "PLoS Biology 9(6):e1001085",
        "doi": "10.1371/journal.pbio.1001085",
        "categories": "2",
        "summary": "Demonstrates Hv1-mediated proton efflux as a key pH homeostasis mechanism in calcifying coccolithophores.",
    },
    {
        "authors": "Quinn P, Bowers RM, Zhang X, et al.",
        "year": "2006",
        "title": "cDNA microarrays as a tool for identification of biomineralization proteins in the coccolithophorid Emiliania huxleyi (Haptophyta)",
        "journal": "Applied and Environmental Microbiology 72(8):5512-5526",
        "doi": "10.1128/AEM.00343-06",
        "categories": "1, 3, 5",
        "summary": "Calcification-associated transcript profiling identified gamma-carbonic anhydrase and vesicle-trafficking factors including SNAP/RabGAP candidates.",
    },
    {
        "authors": "Nam O, Suzuki I, Shiraiwa Y, Jin ES",
        "year": "2020",
        "title": "Association of Phosphatidylinositol-Specific Phospholipase C with Calcium-Induced Biomineralization in the Coccolithophore Emiliania huxleyi",
        "journal": "Microorganisms 8(9):1389",
        "doi": "10.3390/microorganisms8091389",
        "categories": "6",
        "summary": "Supports PI-PLC as a calcification-associated signaling component during calcium-induced biomineralization.",
    },
    {
        "authors": "Kayano K, Shiraiwa Y",
        "year": "2009",
        "title": "Physiological regulation of coccolith polysaccharide production by phosphate availability in the coccolithophorid Emiliania huxleyi",
        "journal": "Plant and Cell Physiology 50(8):1522-1531",
        "doi": "10.1093/pcp/pcp097",
        "categories": "4",
        "summary": "Direct evidence that coccolith polysaccharide production is coupled to calcification and regulated physiologically.",
    },
    {
        "authors": "Dedman CJ, Chauhan N, González-Lanchas A, et al.",
        "year": "2024",
        "title": "Exploring proteins within the coccolith matrix",
        "journal": "Scientific Reports 14:31821",
        "doi": "10.1038/s41598-024-83052-9",
        "categories": "3, 4, 6",
        "summary": "Cross-species coccolith-matrix proteomics highlighting pentapeptide repeats, 14-3-3 domains, SAM domains, protease inhibitors, and glycan-remodeling enzymes.",
    },
]

REFERENCE_BY_DOI = {ref["doi"]: ref for ref in LITERATURE_REFERENCES}


def build_taxon_clause() -> str:
    """Return the UniProt query clause restricting results to coccolithophores."""
    return "(" + " OR ".join(COCCOLITHOPHORE_ORGANISM_TERMS) + ")"


def build_category_query(category: dict[str, object], subquery: dict[str, str]) -> str:
    """Build the full UniProt query for one category subquery."""
    return f"{build_taxon_clause()} AND active:true AND ({subquery['query']})"


def is_target_coccolithophore(organism_name: str) -> bool:
    """Keep only true coccolithophore organism records, excluding associates."""
    first_token = organism_name.strip().split(" ", 1)[0]
    lowered = organism_name.lower()
    if first_token not in COCCOLITHOPHORE_GENERA:
        return False
    if "virus" in lowered or "endosymbiont" in lowered:
        return False
    return True


def fetch_url(url: str) -> tuple[str, urllib.response.addinfourl]:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=UNIPROT_TIMEOUT_SECONDS) as response:
        body = response.read().decode("utf-8")
        return body, response


def build_search_url(query: str, format_name: str) -> str:
    params = {
        "query": query,
        "format": format_name,
        "size": str(UNIPROT_PAGE_SIZE),
    }
    if format_name == "tsv":
        params["fields"] = ",".join(UNIPROT_FIELDS)
    return f"{UNIPROT_SEARCH_URL}?{urllib.parse.urlencode(params)}"


def parse_next_link(response: urllib.response.addinfourl) -> str | None:
    link_header = response.headers.get("Link", "")
    match = NEXT_LINK_RE.search(link_header)
    return match.group(1) if match else None


def fetch_tsv_records(query: str) -> list[dict[str, str]]:
    """Fetch all TSV records for a UniProt query, following pagination."""
    url = build_search_url(query=query, format_name="tsv")
    records: list[dict[str, str]] = []

    while url:
        body, response = fetch_url(url)
        reader = csv.DictReader(io.StringIO(body), delimiter="\t")
        for row in reader:
            if not row:
                continue
            records.append(normalize_search_row(row))
        url = parse_next_link(response)

    return records


def normalize_search_row(row: dict[str, str]) -> dict[str, str]:
    """Normalize a UniProt TSV row to stable internal keys."""
    return {
        "accession": row.get("Entry", "").strip(),
        "entry_name": row.get("Entry Name", "").strip(),
        "protein_name": row.get("Protein names", "").strip(),
        "gene_names": row.get("Gene Names", "").strip(),
        "organism": row.get("Organism", "").strip(),
        "organism_id": row.get("Organism (ID)", "").strip(),
        "reviewed": row.get("Reviewed", "").strip(),
        "length": row.get("Length", "").strip(),
        "annotation_score": (
            row.get("Annotation", "").strip()
            or row.get("Annotation Score", "").strip()
        ),
    }


def search_category_hits(category: dict[str, object]) -> list[dict[str, str]]:
    """Query UniProt for all subqueries in a category."""
    hits: list[dict[str, str]] = []
    for subquery in category["subqueries"]:
        query = build_category_query(category, subquery)
        records = fetch_tsv_records(query)
        print(
            f"[{category['slug']}] {subquery['label']}: {len(records)} records",
            file=sys.stderr,
        )
        for record in records:
            if not record["accession"]:
                continue
            if not is_target_coccolithophore(record["organism"]):
                continue
            record = dict(record)
            record["matched_subquery"] = subquery["label"]
            record["matched_query"] = subquery["query"]
            record["evidence_tier"] = subquery["evidence_tier"]
            record["evidence_refs"] = subquery["evidence_refs"]
            hits.append(record)
    return hits


def merge_category_hits(
    category: dict[str, object], hits: Iterable[dict[str, str]]
) -> list[dict[str, str]]:
    """Deduplicate per accession and accumulate matched subqueries."""
    merged: dict[str, dict[str, str]] = {}
    subqueries_seen: dict[str, set[str]] = defaultdict(set)
    tiers_seen: dict[str, set[str]] = defaultdict(set)
    refs_seen: dict[str, set[str]] = defaultdict(set)

    for hit in hits:
        accession = hit["accession"]
        if accession not in merged:
            merged[accession] = {
                "category_slug": category["slug"],
                "category_label": category["label"],
                "accession": accession,
                "entry_name": hit.get("entry_name", ""),
                "protein_name": hit.get("protein_name", ""),
                "gene_names": hit.get("gene_names", ""),
                "organism": hit.get("organism", ""),
                "organism_id": hit.get("organism_id", ""),
                "reviewed": hit.get("reviewed", ""),
                "annotation_score": hit.get("annotation_score", ""),
                "length": hit.get("length", ""),
                "matched_subqueries": "",
                "matched_queries": "",
                "evidence_tiers": "",
                "evidence_refs": "",
            }

        subquery_label = hit.get("matched_subquery", "")
        if subquery_label:
            subqueries_seen[accession].add(subquery_label)

        evidence_tier = hit.get("evidence_tier") or hit.get("evidence_tiers", "")
        if evidence_tier:
            tiers_seen[accession].add(evidence_tier)

        for ref in hit.get("evidence_refs", "").split(";"):
            if ref:
                refs_seen[accession].add(ref)
        matched_query = hit.get("matched_query", "")
        if matched_query:
            merged[accession].setdefault("_matched_queries_set", set())  # type: ignore[arg-type]
            merged[accession]["_matched_queries_set"].add(matched_query)  # type: ignore[index]

    for accession, record in merged.items():
        record["matched_subqueries"] = ";".join(sorted(subqueries_seen[accession]))
        matched_queries = sorted(record.pop("_matched_queries_set", set()))
        record["matched_queries"] = " || ".join(matched_queries)
        record["evidence_tiers"] = ";".join(sorted(tiers_seen[accession]))
        record["evidence_refs"] = ";".join(sorted(refs_seen[accession]))

    return sorted(
        merged.values(),
        key=lambda row: (row["category_slug"], row["organism"], row["accession"]),
    )


def accession_chunks(accessions: Iterable[str], chunk_size: int = 75) -> Iterable[list[str]]:
    """Yield accession lists in safe query-size chunks."""
    batch: list[str] = []
    for accession in accessions:
        batch.append(accession)
        if len(batch) >= chunk_size:
            yield batch
            batch = []
    if batch:
        yield batch


def fetch_fasta_for_accessions(accessions: list[str]) -> str:
    """Fetch FASTA records for a list of UniProt accessions."""
    fasta_parts: list[str] = []
    for batch in accession_chunks(accessions):
        accession_query = " OR ".join(f"accession:{accession}" for accession in batch)
        url = build_search_url(
            query=f"({accession_query}) AND active:true",
            format_name="fasta",
        )
        body, _response = fetch_url(url)
        fasta_parts.append(body.strip())
    return "\n".join(part for part in fasta_parts if part).strip() + "\n"


def write_manifest(output_path: Path, rows: list[dict[str, str]]) -> None:
    """Write the unified manifest TSV."""
    fieldnames = [
        "category_slug",
        "category_label",
        "accession",
        "entry_name",
        "protein_name",
        "gene_names",
        "organism",
        "organism_id",
        "reviewed",
        "annotation_score",
        "length",
        "matched_subqueries",
        "matched_queries",
        "evidence_tiers",
        "evidence_refs",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def split_evidence_refs(evidence_refs: str) -> list[str]:
    """Split semicolon-delimited DOI lists while preserving a stable order."""
    seen: set[str] = set()
    ordered_refs: list[str] = []
    for ref in evidence_refs.split(";"):
        ref = ref.strip()
        if not ref or ref in seen:
            continue
        seen.add(ref)
        ordered_refs.append(ref)
    return ordered_refs


def build_references_and_evidence_rows(
    rows: Iterable[dict[str, str]],
) -> list[dict[str, str]]:
    """Enrich manifest rows with citation strings and evidence summaries."""
    enriched_rows: list[dict[str, str]] = []
    for row in rows:
        doi_refs = split_evidence_refs(row.get("evidence_refs", ""))
        citation_parts: list[str] = []
        title_parts: list[str] = []
        summary_parts: list[str] = []
        for doi in doi_refs:
            ref = REFERENCE_BY_DOI.get(doi)
            if ref is None:
                citation_parts.append(f"DOI:{doi}")
                continue
            citation_parts.append(f"{ref['authors']} ({ref['year']})")
            title_parts.append(ref["title"])
            summary_parts.append(ref["summary"])

        enriched_row = dict(row)
        enriched_row["reference_citations"] = " | ".join(citation_parts)
        enriched_row["reference_titles"] = " | ".join(title_parts)
        enriched_row["reference_summaries"] = " | ".join(summary_parts)
        enriched_rows.append(enriched_row)
    return enriched_rows


def write_references_and_evidence_tsv(
    output_path: Path, rows: list[dict[str, str]]
) -> None:
    """Write the accession-level evidence table."""
    fieldnames = [
        "category_slug",
        "category_label",
        "accession",
        "entry_name",
        "protein_name",
        "gene_names",
        "organism",
        "organism_id",
        "reviewed",
        "annotation_score",
        "length",
        "matched_subqueries",
        "matched_queries",
        "evidence_tiers",
        "evidence_refs",
        "reference_citations",
        "reference_titles",
        "reference_summaries",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def render_references_markdown(rows: Iterable[dict[str, str]] | None = None) -> str:
    """Render the literature/evidence document."""
    rows = list(rows or [])
    lines = [
        "# Coccolithophore Calcification Protein Retrieval",
        "",
        "## UniProt retrieval strategy",
        "",
        "Proteins were downloaded from UniProtKB with six literature-backed functional categories.",
        "Each category was expanded into several keyword/domain subqueries and restricted to coccolithophore taxa by organism-name clauses.",
        "The taxon clause included exact model species names and broader coccolithophore genera to improve recall while keeping the search confined to coccolithophores.",
        "",
        "Category membership is query-based rather than experimentally validated for every accession.",
        "Interpret the evidence tiers as follows:",
        "",
        "- `direct`: explicitly supported in coccolithophore calcification studies.",
        "- `strong`: proteomic, transcriptomic, or domain-based support tied to coccolithogenesis.",
        "- `inferential`: plausible matrix/regulatory candidates included for exhaustiveness.",
        "",
        "Overlaps between category FASTA files are expected because some proteins match multiple literature-backed subqueries.",
        "",
        "## Included Taxon Clause",
        "",
        f"`{build_taxon_clause()}`",
        "",
    ]

    if rows:
        category_counts = Counter(row["category_slug"] for row in rows)
        taxa_counts = Counter(row["organism"] for row in rows)
        lines.extend(
            [
                "## Retrieved Accessions by Category",
                "",
            ]
        )
        for category in CATEGORY_DEFINITIONS:
            lines.append(
                f"- {category['slug']}: {category_counts.get(category['slug'], 0)} accessions"
            )
        lines.extend(
            [
                "",
                "## Observed Coccolithophore Taxa",
                "",
            ]
        )
        for organism, count in sorted(taxa_counts.items()):
            lines.append(f"- {organism}: {count} matched category rows")
        lines.append("")

    lines.extend(
        [
        "## Primary References",
        "",
        ]
    )

    for ref in LITERATURE_REFERENCES:
        lines.extend(
            [
                (
                    f"- {ref['authors']} ({ref['year']}). {ref['title']}. "
                    f"{ref['journal']}. DOI: {ref['doi']}. "
                    f"Used for categories: {ref['categories']}. "
                    f"Evidence: {ref['summary']}"
                )
            ]
        )

    lines.extend(
        [
            "",
            "## Category Notes",
            "",
            "1. Inorganic-carbon acquisition: built around carbonic anhydrases and bicarbonate/anion transporters, motivated primarily by Skeffington 2023, MacKinder 2011, and Quinn 2006.",
            "2. Calcium and pH homeostasis: emphasizes Ca2+ pumps/exchangers, V-ATPases, and Hv1 because those have the strongest direct coccolithophore evidence.",
            "3. Matrix/templating proteins: includes acidic proteins, GPA-linked annotations, adhesion-like domains, and pentapeptide-repeat proteins; this category mixes direct and inferential evidence.",
            "4. Matrix-polysaccharide enzymes: targets CAP-related biosynthesis/remodeling enzymes because CAPs are central to coccolith morphogenesis.",
            "5. Vesicle trafficking: includes SNARE/Rab/AP2 systems plus coat and cytoskeleton-linked trafficking factors because coccolith growth occurs in a Golgi-derived vesicle.",
            "6. Signaling/regulators: includes PI-PLC, 14-3-3, kinases, SAM-domain proteins, calcium sensors, and broad transcription-factor annotations; this is the least specific category and should be treated as an upstream-candidate set.",
            "",
            "## Output Files",
            "",
            "- One FASTA file per category, named with the category slug.",
            "- `manifest.tsv` with the matched query labels, evidence tiers, and literature references per accession/category row.",
            "",
        ]
    )

    return "\n".join(lines) + "\n"


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def run(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    all_rows: list[dict[str, str]] = []

    for category in CATEGORY_DEFINITIONS:
        raw_hits = search_category_hits(category)
        merged_hits = merge_category_hits(category, raw_hits)
        all_rows.extend(merged_hits)

        fasta_path = output_dir / f"{category['slug']}.fasta"
        if merged_hits:
            accessions = [row["accession"] for row in merged_hits]
            fasta_text = fetch_fasta_for_accessions(accessions)
            write_text(fasta_path, fasta_text)
        else:
            write_text(fasta_path, "")

        print(
            f"Wrote {len(merged_hits)} accessions to {fasta_path}",
            file=sys.stderr,
        )

    write_manifest(output_dir / "manifest.tsv", all_rows)
    evidence_rows = build_references_and_evidence_rows(all_rows)
    write_references_and_evidence_tsv(output_dir / "references_and_evidence.tsv", evidence_rows)
    write_text(
        output_dir / "references_and_evidence.md",
        render_references_markdown(all_rows),
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Download coccolithophore calcification-related proteins from UniProt."
    )
    parser.add_argument(
        "-o",
        "--output-dir",
        default="uniprot_coccolithophore_calcification",
        help=(
            "Output directory for category FASTA files, manifest, and references "
            "(default: uniprot_coccolithophore_calcification)"
        ),
    )
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    try:
        run(output_dir)
    except urllib.error.URLError as exc:  # pragma: no cover - network failure path
        raise SystemExit(f"UniProt request failed: {exc}") from exc


if __name__ == "__main__":
    main()
