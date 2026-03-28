from pathlib import Path
import csv
import io
import json
import re
import textwrap
from collections import Counter, defaultdict
from datetime import date

import requests

TODAY = str(date.today())
OUTDIR = Path('/mnt/user-data/outputs/coccolithophore_calcification_uniprot_' + TODAY)
OUTDIR.mkdir(parents=True, exist_ok=True)

BASE = 'https://rest.uniprot.org/uniprotkb/stream'
FIELDS = 'accession,id,protein_name,gene_primary,gene_names,organism_name,organism_id,length,annotation_score,protein_existence,reviewed'
TAXA = [
    {'taxon_id': 2903, 'name': 'Emiliania huxleyi'},
    {'taxon_id': 280463, 'name': 'Emiliania huxleyi strain CCMP1516'},
    {'taxon_id': 38817, 'name': 'Gephyrocapsa oceanica'},
    {'taxon_id': 221442, 'name': 'Coccolithus braarudii'},
    {'taxon_id': 127549, 'name': 'Calcidiscus leptoporus'},
    {'taxon_id': 418940, 'name': 'Scyphosphaera apsteinii'},
    {'taxon_id': 35137, 'name': 'Ochrosphaera neapolitana'},
    {'taxon_id': 13221, 'name': 'Chrysotila carterae'},
]
TAXON_QUERY = '(' + ' OR '.join(f'taxonomy_id:{t["taxon_id"]}' for t in TAXA) + ')'
SESSION = requests.Session()
SESSION.headers.update({'User-Agent': 'DeerFlow UniProt coccolithophore retrieval'})

CATEGORIES = [
    {
        'slug': '01_inorganic_carbon_acquisition_and_carbonate_chemistry',
        'title': 'Inorganic-carbon acquisition and carbonate chemistry',
        'description': 'Carbonic anhydrases and inorganic-carbon transport systems linked to dissolved inorganic carbon delivery and carbonate chemistry near the calcifying system.',
        'terms': [
            'protein_name:"carbonic anhydrase"',
            'protein_name:"bicarbonate transporter"',
            'protein_name:"anion exchanger"',
            'protein_name:"sodium bicarbonate cotransporter"',
            'protein_name:"chloride bicarbonate exchanger"',
            'protein_name:"solute carrier family 4"',
            'protein_name:"solute carrier family 26"',
            'gene:slc4',
            'gene:slc26',
        ],
        'match_rules': {
            'carbonic anhydrase': ['carbonic anhydrase'],
            'bicarbonate transporter': ['bicarbonate transporter', 'sodium bicarbonate cotransporter'],
            'anion exchanger': ['anion exchanger', 'chloride bicarbonate exchanger'],
            'slc4 family': ['solute carrier family 4', 'slc4'],
            'slc26 family': ['solute carrier family 26', 'slc26'],
        },
    },
    {
        'slug': '02_calcium_delivery_and_proton_pH_homeostasis',
        'title': 'Calcium delivery and proton or pH homeostasis',
        'description': 'Ca2+ pumps and exchangers, Na+/Ca2+ transport systems, V-type ATPases, and proton channels implicated in supplying calcium or removing calcification-derived protons.',
        'terms': [
            'protein_name:"calcium-transporting ATPase"',
            'protein_name:"calcium ATPase"',
            'protein_name:"cation exchanger"',
            'protein_name:"sodium calcium exchanger"',
            'protein_name:"sodium potassium calcium exchanger"',
            'protein_name:"solute carrier family 24"',
            'protein_name:"vacuolar ATPase"',
            'protein_name:"V-type proton ATPase"',
            'protein_name:"proton ATPase"',
            'protein_name:"proton channel"',
            'protein_name:"voltage-gated proton channel"',
            'gene:cax',
            'gene:slc24',
            'gene:hvcn',
            'gene:hv1',
            'gene:ncx',
            'gene:nckx',
        ],
        'match_rules': {
            'calcium ATPase': ['calcium-trans', 'calcium atpase'],
            'cation exchanger CAX-like': ['cation exchanger', 'cax'],
            'sodium calcium exchanger': ['sodium calcium exchanger', 'ncx'],
            'sodium potassium calcium exchanger SLC24-like': ['sodium potassium calcium exchanger', 'solute carrier family 24', 'slc24', 'nckx'],
            'V-type ATPase': ['vacuolar atpase', 'v-type proton atpase'],
            'proton channel Hv1-like': ['proton channel', 'voltage-gated proton channel', 'hv1', 'hvcn'],
        },
    },
    {
        'slug': '03_organic_matrix_crystal_templating_and_adhesion',
        'title': 'Organic matrix, crystal templating, and adhesion proteins',
        'description': 'Acidic and adhesion-like proteins that may bind ions, interact with coccolith-associated polysaccharides, or template crystal growth and morphology.',
        'terms': [
            'protein_name:"acidic protein"',
            'protein_name:"matrix protein"',
            'protein_name:lectin',
            'protein_name:fibronectin',
            'protein_name:"MAM domain"',
            'protein_name:SEL1',
            'protein_name:adhesion',
            'protein_name:"low complexity"',
            'gene:gpa',
        ],
        'match_rules': {
            'acidic matrix protein': ['acidic protein', 'matrix protein', 'gpa'],
            'lectin domain protein': ['lectin'],
            'fibronectin domain protein': ['fibronectin'],
            'MAM domain protein': ['mam domain'],
            'SEL1-like repeat protein': ['sel1'],
            'adhesion-like protein': ['adhesion'],
            'low-complexity protein': ['low complexity'],
        },
    },
    {
        'slug': '04_matrix_polysaccharide_biosynthesis_and_remodeling',
        'title': 'Matrix-polysaccharide biosynthesis and remodeling',
        'description': 'Glycan synthesis, sulfation, extension, trimming, and recycling functions potentially involved in coccolith-associated polysaccharide and base-plate scaffolds.',
        'terms': [
            'protein_name:glycosyltransferase',
            'protein_name:sulfotransferase',
            'protein_name:"polysaccharide synthase"',
            'protein_name:"glycoside hydrolase"',
            'protein_name:glycosidase',
            'protein_name:mannosidase',
            'protein_name:galactosyltransferase',
            'protein_name:fucosyltransferase',
            'protein_name:xylosyltransferase',
            'protein_name:glucuronosyltransferase',
            'protein_name:glucosyltransferase',
            'protein_name:"carbohydrate esterase"',
            'protein_name:"polysaccharide deacetylase"',
        ],
        'match_rules': {
            'glycosyltransferase': ['glycosyltransferase', 'galactosyltransferase', 'fucosyltransferase', 'xylosyltransferase', 'glucuronosyltransferase', 'glucosyltransferase'],
            'sulfotransferase': ['sulfotransferase'],
            'polysaccharide synthase': ['polysaccharide synthase'],
            'glycoside hydrolase': ['glycoside hydrolase', 'glycosidase', 'mannosidase'],
            'carbohydrate esterase': ['carbohydrate esterase'],
            'polysaccharide deacetylase': ['polysaccharide deacetylase'],
        },
    },
    {
        'slug': '05_coccolith_vesicle_biogenesis_trafficking_and_membrane_remodeling',
        'title': 'Coccolith-vesicle biogenesis, trafficking, and membrane remodeling',
        'description': 'Vesicle targeting, docking, fusion, coat, adaptor, membrane-remodeling, and cytoskeleton-linked trafficking proteins potentially involved in coccolith vesicle dynamics.',
        'terms': [
            'protein_name:SNARE',
            'protein_name:syntaxin',
            'protein_name:synaptobrevin',
            'protein_name:"vesicle-associated membrane"',
            'protein_name:Rab',
            'protein_name:adaptin',
            'protein_name:clathrin',
            'protein_name:coatomer',
            'protein_name:COPI',
            'protein_name:COPII',
            'protein_name:exocyst',
            'protein_name:dynamin',
            'protein_name:myosin',
            'protein_name:kinesin',
            'protein_name:dynein',
            'protein_name:"sorting nexin"',
        ],
        'match_rules': {
            'SNARE or syntaxin family': ['snare', 'syntaxin', 'synaptobrevin', 'vesicle-associated membrane'],
            'Rab GTPase': ['rab'],
            'AP2 or adaptin': ['adaptin'],
            'clathrin': ['clathrin'],
            'coatomer COPI': ['coatomer', 'copi'],
            'COPII': ['copii'],
            'exocyst': ['exocyst'],
            'dynamin': ['dynamin'],
            'myosin': ['myosin'],
            'kinesin': ['kinesin'],
            'dynein': ['dynein'],
            'sorting nexin': ['sorting nexin'],
        },
    },
    {
        'slug': '06_signaling_and_gene_control_regulators',
        'title': 'Signaling and gene-control regulators',
        'description': 'Upstream signaling and regulatory proteins that can couple calcium, stress, or developmental state to transport, secretion, or coccolith vesicle behavior.',
        'terms': [
            'protein_name:calmodulin',
            'protein_name:"calcium-binding protein"',
            'protein_name:"calcium-dependent protein kinase"',
            'protein_name:"serine threonine-protein kinase"',
            'protein_name:"receptor-like kinase"',
            'protein_name:"phosphoinositide phospholipase C"',
            'protein_name:"phospholipase C"',
            'protein_name:"14-3-3"',
            'protein_name:"SAM domain"',
            'protein_name:"transcription factor"',
            'protein_name:"EF-hand"',
            'protein_name:calcineurin',
        ],
        'match_rules': {
            'calmodulin or calcium sensor': ['calmodulin', 'calcium-binding protein', 'ef-hand'],
            'calcium-dependent protein kinase': ['calcium-dependent protein kinase'],
            'serine-threonine kinase or receptor-like kinase': ['serine threonine-protein kinase', 'receptor-like kinase'],
            'phospholipase C': ['phospholipase c', 'phosphoinositide phospholipase c'],
            '14-3-3 protein': ['14-3-3'],
            'SAM-domain protein': ['sam domain'],
            'transcription factor': ['transcription factor'],
            'calcineurin': ['calcineurin'],
        },
    },
    {
        'slug': '07_additional_ion_transport_related_functions',
        'title': 'Additional ion transport-related functions',
        'description': 'Broad auxiliary ion-transport proteins that may contribute to coccolithophore ion balance, vesicle chemistry, or membrane potential, including sodium, chloride, potassium, magnesium, sulfate, phosphate, and trace-metal transport systems.',
        'terms': [
            'protein_name:"sodium hydrogen exchanger"',
            'protein_name:"Na+/H+ exchanger"',
            'protein_name:"sodium proton exchanger"',
            'protein_name:"sodium transporter"',
            'protein_name:"chloride channel"',
            'protein_name:"chloride transporter"',
            'protein_name:"chloride channel protein"',
            'protein_name:"potassium channel"',
            'protein_name:"potassium transporter"',
            'protein_name:"magnesium transporter"',
            'protein_name:"sulfate transporter"',
            'protein_name:"phosphate transporter"',
            'protein_name:"metal ion transporter"',
            'protein_name:"zinc transporter"',
            'protein_name:"iron transporter"',
            'protein_name:"copper transporter"',
            'protein_name:"manganese transporter"',
            'protein_name:"cation diffusion facilitator"',
            'protein_name:"ABC transporter"',
            'gene:nhx',
            'gene:nhe',
            'gene:clc',
            'gene:kch',
            'gene:ktr',
            'gene:mgt',
            'gene:corA',
            'gene:sultr',
            'gene:pht',
            'gene:zip',
            'gene:znt',
            'gene:ctr',
            'gene:ftr',
        ],
        'match_rules': {
            'Na+/H+ exchanger': ['na+/h+ exchanger', 'sodium hydrogen exchanger', 'sodium proton exchanger', 'nhx', 'nhe'],
            'chloride channel or transporter': ['chloride channel', 'chloride transporter', 'clc'],
            'potassium channel or transporter': ['potassium channel', 'potassium transporter', 'kch', 'ktr'],
            'magnesium transporter': ['magnesium transporter', 'mgt', 'cora'],
            'sulfate transporter': ['sulfate transporter', 'sultr'],
            'phosphate transporter': ['phosphate transporter', 'pht'],
            'metal ion transporter': ['metal ion transporter', 'cation diffusion facilitator', 'zinc transporter', 'iron transporter', 'copper transporter', 'manganese transporter', 'zip', 'znt', 'ctr', 'ftr'],
            'ABC transporter': ['abc transporter'],
        },
    },
]

REFERENCES = [
    {
        'category': 'Inorganic-carbon acquisition and carbonate chemistry',
        'citation_key': 'Skeffington2023',
        'title': 'A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.',
        'year': 2023,
        'authors': 'Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.',
        'journal': 'Nature Communications',
        'doi': '10.1038/s41467-023-39336-1',
        'pmid': '37353496',
        'url': 'https://doi.org/10.1038/s41467-023-39336-1',
        'evidence_summary': 'Joint proteomic and genomic analysis highlighted a bicarbonate transporter and a beta-carbonic anhydrase among strong calcification candidates in coccolithophores, supporting retrieval of carbonic anhydrases and bicarbonate or anion transport systems.',
    },
    {
        'category': 'Calcium delivery and proton or pH homeostasis',
        'citation_key': 'Taylor2011',
        'title': 'A voltage-gated H+ channel underlying pH homeostasis in calcifying coccolithophores.',
        'year': 2011,
        'authors': 'Taylor AR, Chrachri A, Wheeler G, Goddard H, Brownlee C.',
        'journal': 'PLoS Biology',
        'doi': '10.1371/journal.pbio.1001085',
        'pmid': '21713028',
        'url': 'https://doi.org/10.1371/journal.pbio.1001085',
        'evidence_summary': 'Established the role of a voltage-gated proton channel in calcifying coccolithophores, motivating inclusion of proton channels and other proton-handling proteins.',
    },
    {
        'category': 'Calcium delivery and proton or pH homeostasis',
        'citation_key': 'Kottmeier2022',
        'title': 'Reduced H+ channel activity disrupts pH homeostasis and calcification in coccolithophores at low ocean pH.',
        'year': 2022,
        'authors': 'Kottmeier DM, Chrachri A, Langer G, Helliwell KE, Wheeler GL, Brownlee C.',
        'journal': 'Proceedings of the National Academy of Sciences',
        'doi': '10.1073/pnas.2118009119',
        'pmid': '35522711',
        'url': 'https://doi.org/10.1073/pnas.2118009119',
        'evidence_summary': 'Showed that reduced proton-channel activity perturbs pH regulation and calcification, reinforcing inclusion of Hv1-like proton channels and pH-homeostasis machinery.',
    },
    {
        'category': 'Calcium delivery and proton or pH homeostasis',
        'citation_key': 'Triccas2025',
        'title': 'Dynamic change of calcium-rich compartments during coccolithophore biomineralization.',
        'year': 2025,
        'authors': 'Triccas A, Chevrier DM, Verezhak M, Ihli J, Guizar-Sicairos M, Holler M, Scheffel A, Ozaki N, Chamard V, Wood R, Grünewald TA, Nudelman F.',
        'journal': 'Science Advances',
        'doi': '10.1126/sciadv.adv0618',
        'pmid': '40700501',
        'url': 'https://doi.org/10.1126/sciadv.adv0618',
        'evidence_summary': 'Recent cell-biological evidence on calcium-rich compartments supports intensive searching for Ca2+ pumps, exchangers, and associated proton-balance systems in calcifying coccolithophores.',
    },
    {
        'category': 'Organic matrix, crystal templating, and adhesion proteins',
        'citation_key': 'Dedman2024',
        'title': 'Exploring proteins within the coccolith matrix.',
        'year': 2024,
        'authors': 'Dedman CJ, Chauhan N, González-Lanchas A, Baldreki C, Dowle AA, Larson TR, Lee RBY, Rickaby REM.',
        'journal': 'Scientific Reports',
        'doi': '10.1038/s41598-024-83052-9',
        'pmid': '39738514',
        'url': 'https://doi.org/10.1038/s41598-024-83052-9',
        'evidence_summary': 'Coccolith matrix proteomics supports inclusion of acidic matrix proteins and other matrix-associated proteins in templating and mineral-interacting categories.',
    },
    {
        'category': 'Organic matrix, crystal templating, and adhesion proteins',
        'citation_key': 'Skeffington2023_matrix',
        'title': 'A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.',
        'year': 2023,
        'authors': 'Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.',
        'journal': 'Nature Communications',
        'doi': '10.1038/s41467-023-39336-1',
        'pmid': '37353496',
        'url': 'https://doi.org/10.1038/s41467-023-39336-1',
        'evidence_summary': 'The same integrative study also supports matrix-related candidates and contextualizes acidic or scaffold-associated proteins around coccolith biomineralization.',
    },
    {
        'category': 'Matrix-polysaccharide biosynthesis and remodeling',
        'citation_key': 'Skeffington2023_CAP',
        'title': 'A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.',
        'year': 2023,
        'authors': 'Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.',
        'journal': 'Nature Communications',
        'doi': '10.1038/s41467-023-39336-1',
        'pmid': '37353496',
        'url': 'https://doi.org/10.1038/s41467-023-39336-1',
        'evidence_summary': 'Coccolith and coccosphere proteomes contained carbohydrate-metabolism proteins near the calcification machinery, supporting glycosylation and glycan-remodeling retrieval bins.',
    },
    {
        'category': 'Matrix-polysaccharide biosynthesis and remodeling',
        'citation_key': 'Dedman2024_CAP',
        'title': 'Exploring proteins within the coccolith matrix.',
        'year': 2024,
        'authors': 'Dedman CJ, Chauhan N, González-Lanchas A, Baldreki C, Dowle AA, Larson TR, Lee RBY, Rickaby REM.',
        'journal': 'Scientific Reports',
        'doi': '10.1038/s41598-024-83052-9',
        'pmid': '39738514',
        'url': 'https://doi.org/10.1038/s41598-024-83052-9',
        'evidence_summary': 'Matrix-focused proteomics is consistent with searching for enzymes that build or remodel coccolith-associated polysaccharide scaffolds.',
    },
    {
        'category': 'Coccolith-vesicle biogenesis, trafficking, and membrane remodeling',
        'citation_key': 'Durak2017',
        'title': 'The role of the cytoskeleton in biomineralisation in haptophyte algae.',
        'year': 2017,
        'authors': 'Durak GM, Brownlee C, Wheeler GL.',
        'journal': 'Scientific Reports',
        'doi': '10.1038/s41598-017-15562-8',
        'pmid': '29133928',
        'url': 'https://doi.org/10.1038/s41598-017-15562-8',
        'evidence_summary': 'Experimental work on actin and microtubule disruption supports involvement of the cytoskeleton and trafficking-related machinery in coccolith secretion and vesicle dynamics.',
    },
    {
        'category': 'Coccolith-vesicle biogenesis, trafficking, and membrane remodeling',
        'citation_key': 'Skeffington2023_trafficking',
        'title': 'A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.',
        'year': 2023,
        'authors': 'Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.',
        'journal': 'Nature Communications',
        'doi': '10.1038/s41467-023-39336-1',
        'pmid': '37353496',
        'url': 'https://doi.org/10.1038/s41467-023-39336-1',
        'evidence_summary': 'Recent coccolith-associated proteomics additionally motivates broad retrieval of vesicle-trafficking and membrane-remodeling proteins linked to the coccolith vesicle.',
    },
    {
        'category': 'Signaling and gene-control regulators',
        'citation_key': 'Nam2020',
        'title': 'Association of Phosphatidylinositol-Specific Phospholipase C with Calcium-Induced Biomineralization in the Coccolithophore Emiliania huxleyi.',
        'year': 2020,
        'authors': 'Nam O, Suzuki I, Shiraiwa Y, Jin E.',
        'journal': 'Microorganisms',
        'doi': '10.3390/microorganisms8091389',
        'pmid': '32927844',
        'url': 'https://doi.org/10.3390/microorganisms8091389',
        'evidence_summary': 'Directly links phosphoinositide-specific phospholipase C activity to calcium-induced biomineralization, justifying inclusion of phospholipase C and related signaling components.',
    },
    {
        'category': 'Signaling and gene-control regulators',
        'citation_key': 'Skeffington2023_signaling',
        'title': 'A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.',
        'year': 2023,
        'authors': 'Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.',
        'journal': 'Nature Communications',
        'doi': '10.1038/s41467-023-39336-1',
        'pmid': '37353496',
        'url': 'https://doi.org/10.1038/s41467-023-39336-1',
        'evidence_summary': 'Provides support for signaling proteins such as receptor-like kinases, 14-3-3 proteins, and SAM-domain proteins around the calcification machinery.',
    },
    {
        'category': 'Additional ion transport-related functions',
        'citation_key': 'Skeffington2023_aux_ions',
        'title': 'A joint proteomic and genomic investigation provides insights into the mechanism of calcification in coccolithophores.',
        'year': 2023,
        'authors': 'Skeffington A, Fischer A, Sviben S, Brzezinka M, Górka M, Bertinetti L, Woehle C, Huettel B, Graf A, Scheffel A.',
        'journal': 'Nature Communications',
        'doi': '10.1038/s41467-023-39336-1',
        'pmid': '37353496',
        'url': 'https://doi.org/10.1038/s41467-023-39336-1',
        'evidence_summary': 'Integrative coccolithophore proteomics and genomics supports broad consideration of auxiliary transport systems beyond core calcium and bicarbonate machinery, especially where ion balance and vesicle chemistry may intersect with biomineralization.',
    },
    {
        'category': 'Additional ion transport-related functions',
        'citation_key': 'Liu2025_cellular',
        'title': 'Uncertain fate of pelagic calcifying protists: a cellular perspective on a changing ocean.',
        'year': 2025,
        'authors': 'Liu H, Brownlee C, Wheeler GL, Taylor AR, Gibbs SJ, Monteiro FM.',
        'journal': 'ISME Journal',
        'doi': '10.1093/ismejo/wraf007',
        'pmid': '39982421',
        'url': 'https://doi.org/10.1093/ismejo/wraf007',
        'evidence_summary': 'This review emphasizes broader cellular ion-regulatory demands of coccolithophore calcification and environmental response, supporting an auxiliary bin for non-core but potentially relevant ion transporters.',
    },
]


def request_stream(query: str, fmt: str, fields: str | None = None) -> str:
    params = {'query': query, 'format': fmt}
    if fields:
        params['fields'] = fields
    r = SESSION.get(BASE, params=params, timeout=600)
    r.raise_for_status()
    return r.text


def parse_tsv(tsv_text: str):
    reader = csv.DictReader(io.StringIO(tsv_text), delimiter='\t')
    return list(reader)


def fasta_to_dict(fasta_text: str):
    seqs = {}
    header = None
    chunks = []
    accession = None
    for line in fasta_text.splitlines():
        if line.startswith('>'):
            if header is not None and accession is not None:
                seqs[accession] = header + '\n' + '\n'.join(chunks) + '\n'
            header = line
            parts = line.split('|')
            accession = parts[1] if len(parts) > 1 else line[1:].split()[0]
            chunks = []
        else:
            chunks.append(line)
    if header is not None and accession is not None:
        seqs[accession] = header + '\n' + '\n'.join(chunks) + '\n'
    return seqs


def infer_matches(row, match_rules):
    blob = ' '.join([
        row.get('Protein names', ''),
        row.get('Gene Names (primary)', ''),
        row.get('Gene Names', ''),
        row.get('Entry Name', ''),
    ]).lower()
    hits = []
    for label, patterns in match_rules.items():
        for p in patterns:
            if p.lower() in blob:
                hits.append(label)
                break
    return '; '.join(hits)


def sanitize_name(s):
    return re.sub(r'[^A-Za-z0-9._-]+', '_', s).strip('_')


summary = {
    'retrieval_date': TODAY,
    'source': 'UniProt REST API',
    'endpoint': BASE,
    'taxonomic_scope': TAXA,
    'category_counts': {},
    'notes': [
        'Retrieval is query based and deliberately broad within literature-motivated families to favor exhaustiveness.',
        'Only proteins assigned to the specified 7-species coccolithophore scope were downloaded.',
        'Separate FASTA files are category specific; the same accession can appear in multiple categories if it matches multiple retrieval bins.',
    ],
}

combined_rows = {}
combined_categories = defaultdict(set)
combined_matches = defaultdict(set)
combined_fasta = {}

for cat in CATEGORIES:
    query = TAXON_QUERY + ' AND (' + ' OR '.join(cat['terms']) + ')'
    print('Retrieving', cat['slug'])
    tsv_text = request_stream(query, 'tsv', FIELDS)
    fasta_text = request_stream(query, 'fasta')
    rows = parse_tsv(tsv_text)
    fasta_map = fasta_to_dict(fasta_text)

    out_tsv = OUTDIR / f"{cat['slug']}.tsv"
    out_fasta = OUTDIR / f"{cat['slug']}.fasta"

    custom_fieldnames = [
        'category_slug', 'category_title', 'matched_evidence_terms', 'retrieval_query',
        'Entry', 'Entry Name', 'Protein names', 'Gene Names (primary)', 'Gene Names',
        'Organism', 'Organism (ID)', 'Length', 'Annotation', 'Protein existence', 'Reviewed'
    ]
    with out_tsv.open('w', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=custom_fieldnames, delimiter='\t')
        writer.writeheader()
        for row in rows:
            row_out = {
                'category_slug': cat['slug'],
                'category_title': cat['title'],
                'matched_evidence_terms': infer_matches(row, cat['match_rules']),
                'retrieval_query': query,
            }
            for field in custom_fieldnames[4:]:
                row_out[field] = row.get(field, '')
            writer.writerow(row_out)
            acc = row.get('Entry', '')
            if acc:
                if acc not in combined_rows:
                    combined_rows[acc] = {
                        'Entry': row.get('Entry', ''),
                        'Entry Name': row.get('Entry Name', ''),
                        'Protein names': row.get('Protein names', ''),
                        'Gene Names (primary)': row.get('Gene Names (primary)', ''),
                        'Gene Names': row.get('Gene Names', ''),
                        'Organism': row.get('Organism', ''),
                        'Organism (ID)': row.get('Organism (ID)', ''),
                        'Length': row.get('Length', ''),
                        'Annotation': row.get('Annotation', ''),
                        'Protein existence': row.get('Protein existence', ''),
                        'Reviewed': row.get('Reviewed', ''),
                    }
                combined_categories[acc].add(cat['slug'])
                m = infer_matches(row, cat['match_rules'])
                if m:
                    for term in [x.strip() for x in m.split(';') if x.strip()]:
                        combined_matches[acc].add(term)
                if acc in fasta_map:
                    combined_fasta[acc] = fasta_map[acc]

    out_fasta.write_text(fasta_text)

    species_counter = Counter(row.get('Organism', '') for row in rows)
    summary['category_counts'][cat['slug']] = {
        'title': cat['title'],
        'entries': len(rows),
        'species_counts': dict(species_counter.most_common()),
        'fasta_file': out_fasta.name,
        'tsv_file': out_tsv.name,
        'query_terms': cat['terms'],
    }

combined_tsv = OUTDIR / 'combined_deduplicated_all_categories.tsv'
combined_fasta_file = OUTDIR / 'combined_deduplicated_all_categories.fasta'
with combined_tsv.open('w', newline='') as fh:
    fieldnames = [
        'categories', 'matched_evidence_terms',
        'Entry', 'Entry Name', 'Protein names', 'Gene Names (primary)', 'Gene Names',
        'Organism', 'Organism (ID)', 'Length', 'Annotation', 'Protein existence', 'Reviewed'
    ]
    writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter='\t')
    writer.writeheader()
    for acc in sorted(combined_rows):
        row = dict(combined_rows[acc])
        row['categories'] = '; '.join(sorted(combined_categories[acc]))
        row['matched_evidence_terms'] = '; '.join(sorted(combined_matches[acc]))
        writer.writerow(row)

with combined_fasta_file.open('w') as fh:
    for acc in sorted(combined_fasta):
        fh.write(combined_fasta[acc])

summary['combined_unique_accessions'] = len(combined_rows)
summary['combined_deduplicated_tsv'] = combined_tsv.name
summary['combined_deduplicated_fasta'] = combined_fasta_file.name

summary_json = OUTDIR / 'summary.json'
summary_json.write_text(json.dumps(summary, indent=2))

references_tsv = OUTDIR / 'references_and_evidence.tsv'
with references_tsv.open('w', newline='') as fh:
    fieldnames = ['category', 'citation_key', 'title', 'year', 'authors', 'journal', 'doi', 'pmid', 'url', 'evidence_summary']
    writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter='\t')
    writer.writeheader()
    writer.writerows(REFERENCES)

md_lines = []
md_lines.append('# Coccolithophore calcification protein retrieval: references and evidence\n')
md_lines.append(f'Retrieval date: {TODAY}\n')
md_lines.append('## Taxonomic scope\n')
for tax in TAXA:
    md_lines.append(f'- {tax["name"]} (NCBI taxon {tax["taxon_id"]})')
md_lines.append('')
md_lines.append('## Retrieval logic\n')
md_lines.append('This dataset was downloaded from UniProt for the specified 7-species coccolithophore scope. Retrieval was intentionally broad within literature-supported protein families to favor exhaustiveness for downstream curation. Category FASTA files are query-defined, not manually accession-by-accession validated. Broad bins such as trafficking and signaling therefore likely contain false positives alongside plausible calcification-associated candidates.\n')
for cat in CATEGORIES:
    md_lines.append(f'### {cat["title"]}\n')
    md_lines.append(cat['description'] + '\n')
    md_lines.append('UniProt query terms used:')
    for term in cat['terms']:
        md_lines.append(f'- `{term}`')
    md_lines.append('')
    relevant_refs = [r for r in REFERENCES if r['category'] == cat['title']]
    if relevant_refs:
        md_lines.append('Evidence references:')
        for ref in relevant_refs:
            md_lines.append(f'- **{ref["title"]}** ({ref["year"]}). {ref["authors"]}. *{ref["journal"]}*. DOI: [{ref["doi"]}]({ref["url"]}); PMID: {ref["pmid"]}. {ref["evidence_summary"]}')
    else:
        md_lines.append('Evidence references: no category-specific citation was attached in this file beyond the general retrieval rationale.')
    md_lines.append('')

md_lines.append('## Key caveats\n')
md_lines.append('- UniProt records in these taxa are predominantly unreviewed; annotation specificity varies strongly by category.')
md_lines.append('- The same accession can appear in multiple category FASTA files when it matches multiple family-level search terms.')
md_lines.append('- Matrix, trafficking, and signaling bins are biologically justified but broader and more inferential than the transporter-focused bins.')
md_lines.append('- If you want, this retrieval can be followed by stricter evidence-tiering such as a literature-backed shortlist or an annotation-score filtered shortlist.\n')

references_md = OUTDIR / 'references_and_evidence.md'
references_md.write_text('\n'.join(md_lines))

readme = OUTDIR / 'README.md'
readme.write_text(textwrap.dedent(f'''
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
''').strip() + '\n')

print('Wrote outputs to', OUTDIR)
print('Combined unique accessions:', len(combined_rows))
for slug, meta in summary['category_counts'].items():
    print(slug, meta['entries'])
