#!/usr/bin/env python3
"""Practical access: one shared path, and investigational mRNA cancer vaccines.

Public sources only. No patient data, no form, no trial-registry records.
Registry links are the registry page only. Figures below are the ones
supplied for this page; nothing else is added.
"""
from __future__ import annotations

import sys
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_mockup import SITE, crumbs, esc, page_shell, write  # noqa: E402
from build_site import DISCLAIMER_SHORT, fmt_date  # noqa: E402

CHECKED = "Sources last checked 15 Nov 2026"
EVIDENCE_CHECKED = "Sources last checked 26 Dec 2026"

URL = {
    "nci_centers": "https://www.cancer.gov/research/infrastructure/cancer-centers/find",
    "inca_platforms": (
        "https://www.cancer.fr/professionnels-de-sante/parcours-de-soins-des-patients/"
        "traitements/traitements-medicamenteux/les-therapies-ciblees/"
        "les-plateformes-de-genetique-moleculaire-des-cancers/"
        "missions-et-localisation-des-plateformes"
    ),
    "nhs_cvlp": "https://www.southampton.ac.uk/ctu/cancer-vaccine-launch-pad.page",
    "nhs_directory": "https://www.england.nhs.uk/genomics/the-national-genomic-test-directory/",
    "pfmg_cancer": "https://pfmg2025.fr/patients-et-famille/la-medecine-genomique-appliquee-aux-cancers/",
    "pfmg_home": "https://pfmg2025.fr/",
    "ctg": "https://clinicaltrials.gov",
    "who_search": "https://trialsearch.who.int",
    "who_tool": "https://www.who.int/tools/clinical-trials-registry-platform",
    "who_terms": (
        "https://www.who.int/tools/clinical-trials-registry-platform/network/"
        "who-data-set/downloading-records-from-the-ictrp-database"
    ),
    "ctis": "https://euclinicaltrials.eu/search-for-clinical-trials",
    "rojas": "https://www.nature.com/articles/s41586-023-06063-y",
    "long": "https://www.nejm.org/doi/full/10.1056/NEJMoa2609762",
    "merck": (
        "https://www.merck.com/news/merck-and-moderna-will-present-results-from-landmark-phase-3-"
        "interpath-001-trial-for-intismeran-autogene-plus-keytruda-pembrolizumab-at-esmo-2026-"
        "presidential-symposium/"
    ),
    "biontech": (
        "https://www.biontech.com/int/en/home/mediaroom/news/statements/2026/08/"
        "BioNTech-Provides-Update-on-Phase-2-Clinical-Trial-of-Autogene-Cevumeran-"
        "in-Resected-Colorectal-Cancer.html"
    ),
    "nct_interpath": "https://clinicaltrials.gov/study/NCT05933577",
    "nct_imcode": "https://clinicaltrials.gov/study/NCT05968326",
    "nct_bnt": "https://clinicaltrials.gov/study/NCT04486378",
    "msk": "https://www.mskcc.org/",
    "md_anderson": "https://www.mdanderson.org/",
    "dana_farber": "https://www.dana-farber.org/",
    "gustave_roussy": "https://www.gustaveroussy.fr/",
    "mainz": "https://www.unimedizin-mainz.de/",
    "tuebingen": "https://www.medizin.uni-tuebingen.de/",
    "amg_13": "https://www.gesetze-im-internet.de/amg_1976/__13.html",
    "medical_assembly": (
        "https://www.bundesaerztekammer.de/fileadmin/user_upload/BAEK/Aerztetag/"
        "130.DAET/2026-05-15_Beschlussprotokoll_neu_2.pdf"
    ),
    "cegat": "https://cegat.com/",
    "cegat_cancerneo": "https://cegat.com/diagnostics/tumor-diseases/cancerneo/",
    "latzer": "https://www.nature.com/articles/s41467-024-51315-8",
    "peptide_editorial": "https://academic.oup.com/neuro-oncology/article/27/1/302/7904860",
    "ctg_platform_search": "https://clinicaltrials.gov/search?term=personalized%20neoantigen%20peptide%20mRNA",
    "platform_review": "https://www.nature.com/articles/s41587-026-03018-2",
    "weber": "https://pubmed.ncbi.nlm.nih.gov/38246194/",
    "keynote_followup": "https://doi.org/10.1200/JCO-26-00835",
    "rojas_followup": "https://www.nature.com/articles/s41586-024-08508-4",
    "ott": "https://www.nature.com/articles/nature22991",
    "hu": "https://www.nature.com/articles/s41591-020-01206-4",
    "hilf": "https://www.nature.com/articles/s41586-018-0810-y",
    "evx": "https://clinicaltrials.gov/study/NCT05309421",
    "inature": "https://doi.org/10.1016/j.annonc.2026.10.045",
    "priority_review": (
        "https://www.merck.com/news/merck-and-moderna-receive-u-s-fda-priority-review-for-"
        "intismeran-autogene-plus-keytruda-pembrolizumab-as-adjuvant-therapy-for-completely-"
        "resected-stage-iib-iv-melanoma/"
    ),
    "fda_purple_book": "https://purplebooksearch.fda.gov/",
    "ema_medicines": "https://www.ema.europa.eu/en/medicines",
    "medicare_model": "https://doi.org/10.18553/jmcp.2026.32.12.1474",
    "nci_trial_costs": "https://www.cancer.gov/research/participate/clinical-trials/paying",
    "biskup_webinar": (
        "https://community.cancerpatientlab.org/c/learning-sessions/"
        "the-potential-of-personalized-cancer-vaccines-starting-with-brain-cancer-saskia-biskup-md-phd-141"
    ),
    "family_costs": "https://insidestuartshead.co.uk/cegat",
}

ACADEMIC_CENTRES = (
    ("msk", "Memorial Sloan Kettering Cancer Center (MSK)"),
    ("md_anderson", "MD Anderson Cancer Center"),
    ("dana_farber", "Dana-Farber Cancer Institute"),
    ("gustave_roussy", "Gustave Roussy"),
    ("mainz", "University Medical Center Mainz"),
    ("tuebingen", "University Hospital Tübingen"),
)

EVIDENCE_SOURCES = (
    ("ctg_platform_search", "ClinicalTrials.gov platform search", "Registry search", ""),
    ("platform_review", "Nature Biotechnology review", "2026", "Discusses the lack of head-to-head trials."),
    ("weber", "Weber et al., Lancet", "2024", "KEYNOTE-942 primary report."),
    ("keynote_followup", "KEYNOTE-942 five-year report, Journal of Clinical Oncology", "2026", ""),
    ("rojas_followup", "Rojas et al., Nature", "2025", "Follow-up of the same Phase 1 trial."),
    ("ott", "Ott et al., Nature", "2017", "NeoVax."),
    ("hu", "Hu et al., Nature Medicine", "2021", "NeoVax follow-up."),
    ("hilf", "Hilf et al., Nature", "2019", "GAPVAC."),
    ("evx", "EVX-01 Phase 2 study description", "ClinicalTrials.gov", ""),
    ("inature", "iNATURE investigators, Annals of Oncology", "2026 conference abstract", ""),
    ("priority_review", "Merck and Moderna priority review announcement", "22 Dec 2026", ""),
    ("fda_purple_book", "FDA Purple Book", "US database of licensed biologics", ""),
    ("ema_medicines", "EMA medicines database", "EU regulatory information", ""),
    ("medicare_model", "Journal of Managed Care & Specialty Pharmacy", "Dec 2026", "Economic model, not a price."),
    ("nci_trial_costs", "NCI: Who pays for clinical trials?", "US research and routine-care costs", ""),
    ("biskup_webinar", "Cancer Patient Lab webinar summary", "2025", "Reported costs, not a tariff."),
    ("family_costs", "Inside Stuart’s Head: family account", "Costs paid in 2021", "Not a current quote."),
)
EVIDENCE_KEYS = {key for key, *_ in EVIDENCE_SOURCES}

# label, date or other source detail, note appended on the list only
SOURCES = [
    ("nci_centers", "NCI-Designated Cancer Centers finder", "Updated 10 June 2026", ""),
    (
        "inca_platforms",
        "INCa and DGOS molecular-genetics platforms",
        "Page dated 11 Feb 2022. Directory 2020",
        "The page lists 28 hospital platforms. It is not shown here as a current list.",
    ),
    (
        "nhs_cvlp",
        "NHS Cancer Vaccine Launch Pad",
        "Page undated",
        "A national study funded and sponsored by NHS England. It refers people to trials. It is not a licensed treatment.",
    ),
    (
        "nhs_directory",
        "NHS National Genomic Test Directory",
        "Page undated",
        "",
    ),
    (
        "pfmg_cancer",
        "PFMG 2025 cancer page",
        "Aviesan/Inserm. Page undated",
        "Short paraphrase only. PFMG content is not openly licensed.",
    ),
    (
        "pfmg_home",
        "PFMG 2025, preindications and LBM-FMG labs",
        "Aviesan/Inserm. Page undated",
        "",
    ),
    ("ctg", "ClinicalTrials.gov", "Registry home", "Link only. No trial record is copied."),
    (
        "who_search",
        "WHO ICTRP search",
        "Registry search",
        "WHO ICTRP terms bar marketing, promotional or commercial reuse. No trial record is copied.",
    ),
    (
        "who_tool",
        "WHO ICTRP",
        "Registry page",
        "WHO ICTRP terms bar marketing, promotional or commercial reuse. No trial record is copied.",
    ),
    ("ctis", "EU CTIS search", "Registry search", "Link only. No trial record is copied."),
    ("rojas", "Rojas et al., Nature", "10 May 2023", "Phase 1 trial benchmark. Not a country average."),
    (
        "long",
        "Long et al., NEJM",
        "Published 11 Nov 2026",
        "Funded by MSD and Moderna.",
    ),
    (
        "merck",
        "Merck and Moderna release",
        "22 Oct 2026",
        "Still calls intismeran autogene investigational. Overall survival is not mature.",
    ),
    (
        "biontech",
        "BioNTech statement",
        "28 Aug 2026",
        "Colorectal Phase 2 BNT122-01. It says IMcode003 continues as planned.",
    ),
    (
        "nct_interpath",
        "NCT05933577",
        "Registry page only",
        "No trial record is copied.",
    ),
    (
        "nct_imcode",
        "NCT05968326",
        "Registry page only",
        "No trial record is copied.",
    ),
    (
        "nct_bnt",
        "NCT04486378",
        "Registry page only",
        "No trial record is copied. A registry status may lag a sponsor statement.",
    ),
    *((key, label, "Institution home page", "") for key, label in ACADEMIC_CENTRES),
    ("amg_13", "German Medicines Act (AMG) §13", "See subsection 2b", "Manufacturing rules."),
    ("medical_assembly", "German Medical Assembly", "May 2026, resolution Ic-13", ""),
    ("cegat", "CeGaT", "Provider home page", ""),
    ("cegat_cancerneo", "CeGaT CancerNeo", "Provider description", "Describes a test, not a vaccine."),
    ("latzer", "Latzer et al., Nature Communications", "11 Aug 2024", "Observational report, not a trial."),
    ("peptide_editorial", "Neuro-Oncology editorial", "Jan 2025 issue; online 19 Nov 2024", "Discusses self-payment and limits of the report."),
    *EVIDENCE_SOURCES,
]


def link(key: str, label: str) -> str:
    return f'<a href="{esc(URL[key])}">{esc(label)}</a>'


def cite(key: str, label: str, detail: str, *, checked: str = CHECKED) -> str:
    extra = f" {esc(detail)}." if detail else ""
    return (
        f'<p class="fine">Source: {link(key, label)}.{extra} {esc(checked)}.</p>'
    )


def cite_set() -> str:
    """A negative finding across the linked sources, not one new document."""
    return (
        '<p class="fine">Source: <a href="#source-list">the sources linked on this page</a>. '
        f"{esc(CHECKED)}.</p>"
    )


def quote(text: str, footer: str) -> str:
    return (
        '<blockquote class="case-quote"><p>'
        + esc(text)
        + "</p><footer>"
        + footer
        + "</footer></blockquote>"
    )


def care_line() -> str:
    return (
        '<p class="care-line"><span lang="fr">à voir avec l\'équipe soignante.</span> '
        "To discuss with the care team.</p>"
    )


def source_list() -> str:
    items = []
    for key, label, detail, note in SOURCES:
        detail_h = f" {esc(detail)}." if detail else ""
        note_h = f" {esc(note)}" if note else ""
        terms = ""
        if key in ("who_search", "who_tool"):
            terms = " " + link("who_terms", "ICTRP terms on downloading records") + "."
        checked = EVIDENCE_CHECKED if key in EVIDENCE_KEYS else CHECKED
        items.append(
            f"<li>{link(key, label)}.{detail_h}{note_h}{terms} {esc(checked)}.</li>"
        )
    return '<ul class="source-dates">' + "".join(items) + "</ul>"


def page_body() -> str:
    evidence_cite = partial(cite, checked=EVIDENCE_CHECKED)
    find = (
        '<section id="find-a-centre">'
        "<h3>Find a specialist or a centre</h3>"
        "<p>This step starts with the treating team.</p>"
        "<p>Official directories are examples. "
        "The order is not a ranking of countries or centres.</p>"
        "<p>United States. The NCI has a public finder for NCI-Designated Cancer Centers. "
        "The finder was updated on 10 June 2026.</p>"
        + cite("nci_centers", "NCI-Designated Cancer Centers finder", "Updated 10 June 2026")
        + "<p>France. INCa and DGOS describe hospital platforms for molecular genetics. "
        "The page lists 28 hospital platforms. "
        "The page is dated 11 Feb 2022. The directory is from 2020. "
        "It is not a current list.</p>"
        + cite(
            "inca_platforms",
            "INCa and DGOS molecular-genetics platforms",
            "Page dated 11 Feb 2022. Directory 2020",
        )
        + "<p>England. The NHS Cancer Vaccine Launch Pad is a national study. "
        "NHS England funds it and sponsors it. "
        "It refers people to trials. It is not a licensed treatment.</p>"
        + cite("nhs_cvlp", "NHS Cancer Vaccine Launch Pad", "Page undated")
        + "<p>England also publishes the NHS National Genomic Test Directory.</p>"
        + cite("nhs_directory", "NHS National Genomic Test Directory", "Page undated")
        + "</section>"
    )
    tissue = (
        '<section id="tissue-or-biopsy">'
        "<h3>Tissue or biopsy</h3>"
        "<p>This step starts with the treating team.</p>"
        "<p>The PFMG 2025 cancer page says a new biopsy may be necessary. "
        "It says the doctor discusses it and asks for agreement. "
        "PFMG content is not openly licensed. "
        "The lines above are a short paraphrase, not a copy.</p>"
        + cite("pfmg_cancer", "PFMG 2025 cancer page", "Aviesan/Inserm. Page undated")
        + "<p>The NHS Cancer Vaccine Launch Pad page says unused tissue from a "
        "previous surgery or biopsy is used. "
        "The quote is about the Launch Pad itself.</p>"
        + quote(
            "You will not need to undergo an extra procedure",
            "NHS Cancer Vaccine Launch Pad, for the Launch Pad itself. Page undated. "
            + link("nhs_cvlp", "NHS Cancer Vaccine Launch Pad")
            + f". {esc(CHECKED)}.",
        )
        + "<p>The same page says people should ask their local hospital team "
        "if they wish to take part.</p>"
        + cite("nhs_cvlp", "NHS Cancer Vaccine Launch Pad", "Page undated")
        + care_line()
        + "</section>"
    )
    sequencing = (
        '<section id="sequencing">'
        "<h3>Sequencing</h3>"
        "<p>This step starts with the treating team.</p>"
        "<p>The INCa and DGOS platforms page describes NGS for tumour tests, "
        "including targeted NGS and wider gene panels.</p>"
        + cite(
            "inca_platforms",
            "INCa and DGOS molecular-genetics platforms",
            "Page dated 11 Feb 2022. Directory 2020",
        )
        + "<p>The PFMG 2025 cancer page says sequencing can cover a whole exome "
        "or a whole genome.</p>"
        + cite("pfmg_cancer", "PFMG 2025 cancer page", "Aviesan/Inserm. Page undated")
        + "<p>In France, this step points to PFMG 2025 preindications and LBM-FMG labs.</p>"
        + cite("pfmg_home", "PFMG 2025", "Aviesan/Inserm. Page undated")
        + "<p>In England, the NHS National Genomic Test Directory uses these words:</p>"
        + quote(
            "outlines the full range of genomic tests that are commissioned for the NHS in England",
            "NHS National Genomic Test Directory. Page undated. "
            + link("nhs_directory", "NHS National Genomic Test Directory")
            + f". {esc(CHECKED)}.",
        )
        + quote(
            "the patients who are eligible.",
            "NHS National Genomic Test Directory. Page undated. "
            + link("nhs_directory", "NHS National Genomic Test Directory")
            + f". {esc(CHECKED)}.",
        )
        + "<p>No wait time is shown. "
        "No comparable official figure was found in the sources linked on this page.</p>"
        + cite_set()
        + "</section>"
    )
    matching = (
        '<section id="interpretation">'
        "<h3>Interpretation and matching</h3>"
        "<p>This step starts with the treating team.</p>"
        "<p>The PFMG 2025 cancer page says the doctor may propose a targeted drug "
        "or a clinical trial from the molecular findings.</p>"
        + cite("pfmg_cancer", "PFMG 2025 cancer page", "Aviesan/Inserm. Page undated")
        + "<p>The molecular review meeting: General explanation, check with the care team.</p>"
        + "<p>This page links to trial registries only. "
        "It copies no trial record, no count, no status and no location number. "
        "A trial may be named by its registry id, with a link to its registry page.</p>"
        "<ul>"
        f"<li>{link('ctg', 'ClinicalTrials.gov')}</li>"
        f"<li>{link('who_search', 'WHO ICTRP search')} "
        f"and {link('who_tool', 'the WHO ICTRP page')}</li>"
        f"<li>{link('ctis', 'EU CTIS search')}</li>"
        "</ul>"
        "<p>WHO ICTRP terms bar marketing, promotional or commercial reuse. "
        + link("who_terms", "ICTRP terms on downloading records")
        + ".</p>"
        + cite("ctg", "ClinicalTrials.gov", "Registry home")
        + cite("who_search", "WHO ICTRP search", "Registry search")
        + cite("who_tool", "WHO ICTRP", "Registry page")
        + cite("ctis", "EU CTIS search", "Registry search")
        + "</section>"
    )
    reach = (
        '<section id="reach">'
        "<h3>Access, reimbursement and travel</h3>"
        "<p>This step starts with the treating team.</p>"
        "<p>Trial slots, geography and made-to-order manufacturing: "
        "General explanation, check with the care team.</p>"
        "<p>There is no reimbursement table.</p>"
        "<p>One Phase 1 figure is a trial benchmark. It is not a country average. "
        "Rojas et al., Nature, 10 May 2023, report a vaccine produced in ≤6 weeks. "
        "The first dose was ≤9 weeks after surgery.</p>"
        + cite("rojas", "Rojas et al., Nature", "10 May 2023")
        + "<h4>Pricing</h4>"
        "<p><strong>Personalized mRNA (V940 and BNT122): no verified commercial list price.</strong> "
        "No US or EU marketing authorization was found as of December 2026. "
        "Merck and Moderna announced FDA priority review for V940 on 22 December 2026, with a target "
        "decision date of 28 June 2027. Priority review is not approval.</p>"
        + evidence_cite("priority_review", "Merck and Moderna priority review announcement", "22 Dec 2026")
        + evidence_cite("fda_purple_book", "FDA Purple Book", "US database of licensed biologics")
        + evidence_cite("ema_medicines", "EMA medicines database", "EU regulatory information")
        + "<p>A December 2026 US Medicare model estimated a threshold of about US$38,000 per treated "
        "patient at US$150,000 per quality-adjusted life year (QALY). This is a model output, "
        "not a manufacturer price.</p>"
        + evidence_cite("medicare_model", "Journal of Managed Care & Specialty Pharmacy", "Dec 2026")
        + "<p>In clinical trials, sponsors may cover research costs such as the study drug. "
        "Routine care and travel may still cost the participant.</p>"
        + evidence_cite("nci_trial_costs", "NCI: Who pays for clinical trials?", "US guidance")
        + "<p><strong>Private German peptide vaccines: no verified current public tariff.</strong> "
        "The CeGaT CancerNeo page describes diagnostics, not a vaccine price. A 2025 Cancer Patient Lab "
        "webinar summary reported US$10,000–20,000 for diagnostics and up to US$60,000 for manufacturing, "
        "treatment and monitoring. A family reported paying about €10,000 for diagnostics, "
        "€39,000 for the vaccine treatment and €3,000 for monitoring in 2021. "
        "These are reported historical examples, not current quotes.</p>"
        + evidence_cite("cegat_cancerneo", "CeGaT CancerNeo", "Provider description")
        + evidence_cite("biskup_webinar", "Cancer Patient Lab webinar summary", "2025")
        + evidence_cite("family_costs", "Inside Stuart’s Head: family account", "Costs paid in 2021")
        + care_line()
        + "</section>"
    )
    caution = (
        '<div class="case-banner" role="note">'
        "<strong>One setting. One combination. Not an approval.</strong> "
        "Overall survival is not mature. The colorectal trial was stopped. "
        "These products are not ranked."
        "</div>"
    )
    intismeran = (
        '<section id="intismeran">'
        "<h3>Intismeran autogene (V940 / mRNA-4157)</h3>"
        "<p>Merck Sharp &amp; Dohme and Moderna. Investigational.</p>"
        "<p>Phase 3 INTerpath-001 is "
        + link("nct_interpath", "NCT05933577")
        + ". The link is the registry page only.</p>"
        "<p>It is adjuvant intismeran plus pembrolizumab, versus pembrolizumab alone, "
        "after complete resection of stage IIB–IV cutaneous melanoma.</p>"
        + cite("long", "Long et al., NEJM", "Published 11 Nov 2026")
        + "<p>Long et al. published the results in the NEJM on 11 Nov 2026. "
        "MSD and Moderna funded the paper.</p>"
        "<p>1,137 were randomised (757 vs 380). "
        "The written order is intismeran plus pembrolizumab, then pembrolizumab alone.</p>"
        "<p>Median follow-up was 24.6 months.</p>"
        "<p>24-month recurrence-free survival was 82.2% vs 70.0% (two-sided P&lt;0.001), "
        "in that same order.</p>"
        "<p>24-month distant-metastasis-free survival was 88.5% vs 80.2% (P=0.002), "
        "in that same order.</p>"
        "<p>Grade ≥3 adverse events were 23.6% vs 20.3%, in that same order.</p>"
        + cite("long", "Long et al., NEJM", "Published 11 Nov 2026. Funded by MSD and Moderna")
        + "<p>A Merck and Moderna release of 22 Oct 2026 still calls it investigational. "
        "It says overall survival is not mature.</p>"
        + quote(
            "designed and produced using a patient's tumor sample",
            "Merck and Moderna release, 22 Oct 2026. " + link("merck", "Release") + f". {esc(CHECKED)}.",
        )
        + quote(
            "a synthetic mRNA coding for up to 34 neoantigens.",
            "Merck and Moderna release, 22 Oct 2026. " + link("merck", "Release") + f". {esc(CHECKED)}.",
        )
        + cite("merck", "Merck and Moderna release", "22 Oct 2026")
        + "<p>These melanoma figures are one setting and one combination. "
        "They are not an approval. Overall survival is not mature.</p>"
        + "</section>"
    )
    cevumeran = (
        '<section id="cevumeran">'
        "<h3>Autogene cevumeran (BNT122)</h3>"
        "<p>BioNTech and Genentech. Investigational.</p>"
        "<p>A Phase 1 study in pancreatic cancer is in Rojas et al., Nature, 10 May 2023. "
        "Neoantigen selection in that study is bioinformatic neoantigen prediction.</p>"
        + quote(
            "bioinformatically predicted and ranked by immunogenicity",
            "Methods. Rojas et al., Nature, 10 May 2023. "
            + link("rojas", "Nature")
            + f". {esc(CHECKED)}.",
        )
        + "<p>The same paper reports neoantigen-specific T cells in 8 of 16 patients.</p>"
        + cite("rojas", "Rojas et al., Nature", "10 May 2023")
        + "<p>Phase 2 IMcode003, "
        + link("nct_imcode", "NCT05968326")
        + ", is in resected pancreatic cancer. "
        "The 28 Aug 2026 BioNTech statement says it continues as planned. "
        "The registry link is the page only. No registry fields are copied. "
        "A registry status may lag a sponsor statement.</p>"
        + cite("biontech", "BioNTech statement", "28 Aug 2026")
        + "<p>On 28 Aug 2026 BioNTech said it had decided to terminate the colorectal "
        "Phase 2 study BNT122-01, "
        + link("nct_bnt", "NCT04486378")
        + ". The data safety monitoring board noted a numerical imbalance in "
        "overall survival between treatment arms.</p>"
        + quote(
            "decided to terminate",
            "BioNTech statement, 28 Aug 2026. " + link("biontech", "Statement") + f". {esc(CHECKED)}.",
        )
        + quote(
            "a numerical imbalance in overall survival between treatment arms",
            "BioNTech statement, 28 Aug 2026, on what the data safety monitoring board noted. "
            + link("biontech", "Statement")
            + f". {esc(CHECKED)}.",
        )
        + cite("biontech", "BioNTech statement", "28 Aug 2026")
        + "<p>A registry status may lag a sponsor statement.</p>"
        + "</section>"
    )
    academic_centres = (
        '<section id="academic-centres">'
        "<h3>Academic centres</h3>"
        "<p>These centres are examples, not a ranking. Access to the investigational "
        "mRNA vaccines above is through clinical trials. This step starts with the "
        "treating team. These links do not show which trials are open at each centre.</p>"
        "<ul>"
        + "".join(f"<li>{link(key, label)}</li>" for key, label in ACADEMIC_CENTRES)
        + "</ul>"
        + care_line()
        + "</section>"
    )
    heilversuch = (
        '<section id="heilversuch">'
        "<h3>Germany: individueller Heilversuch and bespoke N=1 pathways</h3>"
        '<p>In Germany, a physician may consider an <em lang="de">individueller Heilversuch</em> '
        "(individual healing attempt) outside a clinical trial when no effective standard "
        "options remain. The decision is for one patient.</p>"
        + cite("medical_assembly", "German Medical Assembly", "May 2026, resolution Ic-13")
        + "<p>The German Medicines Act (AMG), §13(2b), provides a limited exemption "
        "from the manufacturing licence requirement for certain medicines made under a "
        "clinician’s direct responsibility for a named patient. It excludes advanced "
        "therapy medicinal products. It is not a general permission to provide experimental treatments.</p>"
        + cite("amg_13", "German Medicines Act (AMG) §13", "See subsection 2b")
        + "<p>"
        + link("cegat", "CeGaT")
        + " in Tübingen offers tumour analysis for personalised vaccine design, "
        "not the vaccine itself.</p>"
        + cite("cegat_cancerneo", "CeGaT CancerNeo", "Provider description")
        + "<p>CeGaT researchers co-authored a report on bespoke neoantigen peptide "
        "vaccines given as individual healing attempts. These are peptide vaccines, "
        "not mRNA vaccines. The patients in that report paid for the treatment themselves.</p>"
        + cite("latzer", "Latzer et al., Nature Communications", "11 Aug 2024")
        + cite("peptide_editorial", "Neuro-Oncology editorial", "19 Nov 2024")
        + "<p>A single-patient (N=1) treatment attempt is not a marketing authorisation "
        "and is not a randomised clinical trial. In contrast, structured mRNA vaccine trials "
        "such as those for V940 and BNT122 follow a common study plan across participants.</p>"
        + care_line()
        + "</section>"
    )
    vaccine_evidence = (
        '<section id="vaccine-evidence">'
        "<h3>Peptide vs mRNA personalized cancer vaccines: clinical evidence</h3>"
        "<p><strong>Better studied, not proven more effective.</strong> No randomized head-to-head "
        "human trial was found comparing personalized neoantigen peptide and mRNA cancer vaccines. "
        "The strongest mRNA data below apply to one product, in combination with another treatment, "
        "in one type of cancer. They do not show that the mRNA platform is superior.</p>"
        + evidence_cite("ctg_platform_search", "ClinicalTrials.gov platform search", "Registry search")
        + evidence_cite("platform_review", "Nature Biotechnology review", "2026")
        + "<h4>V940 (intismeran autogene, mRNA)</h4>"
        "<p>Phase 3 INTerpath-001 randomized 1,137 people after melanoma surgery. At 24 months, "
        "recurrence-free survival (RFS) was 82.2% with V940 plus pembrolizumab vs 70.0% with "
        "pembrolizumab plus placebo (P&lt;0.001). Distant-metastasis-free survival (DMFS) was 88.5% vs "
        "80.2% (P=0.002). The RFS hazard ratio (HR) was 0.99 before six months and 0.42 after "
        "six months. An overall survival benefit has not been established.</p>"
        + evidence_cite("long", "Long et al., NEJM", "Nov 2026")
        + evidence_cite("merck", "Merck and Moderna release", "22 Oct 2026")
        + "<p>Phase 2b KEYNOTE-942 randomized 157 people with resected melanoma to V940 plus "
        "pembrolizumab or pembrolizumab alone. The initial RFS HR was 0.561 (95% CI 0.309–1.017). "
        "At the descriptive five-year follow-up, the RFS HR was 0.510 and the DMFS HR was 0.411.</p>"
        + evidence_cite("weber", "Weber et al., Lancet", "2024")
        + evidence_cite("keynote_followup", "KEYNOTE-942 five-year report, Journal of Clinical Oncology", "2026")
        + "<h4>BNT122 (autogene cevumeran, mRNA)</h4>"
        "<p>In a Phase 1 study after pancreatic cancer surgery, 8 of 16 vaccinated patients had a "
        "measured T-cell response. At a median 3.2 years of follow-up, median RFS was not reached "
        "in immune responders and was 13.4 months in nonresponders. This was not a randomized "
        "comparison, and patients received other treatments too. Randomized Phase 2 IMCODE003 "
        "is ongoing.</p>"
        + evidence_cite("rojas", "Rojas et al., Nature", "2023")
        + evidence_cite("rojas_followup", "Rojas et al., Nature", "2025")
        + evidence_cite("nct_imcode", "IMCODE003 (NCT05968326)", "Registry study description")
        + "<h4>Private German neoantigen peptide treatment</h4>"
        "<p>Latzer et al. retrospectively reviewed 173 self-paying glioblastoma patients who received CeGaT-associated "
        "peptide vaccines outside a trial. The median time from diagnosis to first vaccination was "
        "10.3 months. Matching to historical controls cannot rule out selection bias, including "
        "that patients had to live long enough to start vaccination.</p>"
        + evidence_cite("latzer", "Latzer et al., Nature Communications", "2024")
        + evidence_cite("peptide_editorial", "Neuro-Oncology editorial", "2025 issue")
        + "<h4>Other personalized peptide trials</h4>"
        "<p>Early studies of NeoVax in melanoma and GAPVAC in glioblastoma documented immune "
        "responses. The Phase 2 EVX-01 melanoma trial used one treatment group, with no randomized "
        "control group.</p>"
        + evidence_cite("ott", "Ott et al., Nature", "2017")
        + evidence_cite("hu", "Hu et al., Nature Medicine", "2021")
        + evidence_cite("hilf", "Hilf et al., Nature", "2019")
        + evidence_cite("evx", "EVX-01 Phase 2 study description", "ClinicalTrials.gov")
        + "<p>The iNATURE Phase 2 conference abstract is a counterexample: it reports 35 people "
        "randomized to a personalized peptide vaccine or placebo, both with radiotherapy. Median "
        "progression-free survival was 10.3 vs 3.1 months (HR 0.29). This is evidence for a "
        "different treatment in a different setting. The gap is in the design and maturity of "
        "the evidence, not proof that either platform works better.</p>"
        + evidence_cite("inature", "iNATURE investigators, Annals of Oncology", "2026 conference abstract")
        + "</section>"
    )
    return (
        "<h1>Practical access</h1>"
        '<p class="lede">One shared path. It is the same for everyone. '
        "It is not a care plan. Each step starts with the treating team. "
        "Country names are examples. This page is not a ranking of treatments, "
        "countries or centres.</p>"
        '<p class="confidence-line">Not medical advice. Talk to your oncologist. '
        f"{esc(CHECKED)} for the original access guidance. "
        f"{esc(EVIDENCE_CHECKED)} for the evidence and pricing update.</p>"
        "<p>The 12 November 2026 snapshot date on this page is the site-wide date "
        "for the data tables. "
        f"{esc(CHECKED)}.</p>"
        '<article class="practical-access">'
        "<h2>A common path</h2>"
        + find
        + tissue
        + sequencing
        + matching
        + reach
        + "<h2>Personalised mRNA cancer vaccines today</h2>"
        + '<p><strong>All are investigational.</strong></p>'
        + caution
        + intismeran
        + cevumeran
        + academic_centres
        + heilversuch
        + '<section id="false-hope">'
        + "<h3>Read the figures with care</h3>"
        + "<p>One setting. One combination. Not an approval. "
        "Overall survival is not mature. The colorectal trial was stopped.</p>"
        + cite("long", "Long et al., NEJM", "Published 11 Nov 2026")
        + cite("merck", "Merck and Moderna release", "22 Oct 2026")
        + cite("biontech", "BioNTech statement", "28 Aug 2026")
        + "</section>"
        + vaccine_evidence
        + '<section id="source-list">'
        + "<h2>Sources</h2>"
        + f"<p><strong>{esc(EVIDENCE_CHECKED)} for the new evidence and pricing sources.</strong></p>"
        + source_list()
        + "</section>"
        + "</article>"
    )


def merged_notice(snap: dict) -> str:
    return (
        '<div class="notice notice-short" role="note">'
        f"<strong>{esc(DISCLAIMER_SHORT)}</strong> "
        "This page is one shared path and a public note. "
        "It is not a care plan, a diagnosis or a treatment recommendation. "
        "It is not a ranking of treatments, countries or centres. "
        "There is no live AI on this page, and no collection of patient data. "
        "The "
        f'<time datetime="{esc(snap["snapshotDate"])}">{esc(fmt_date(snap["snapshotDate"]))}</time> '
        "snapshot is the site-wide date for the data tables. "
        f"{esc(EVIDENCE_CHECKED)} for the evidence and pricing update. "
        '<a href="notice.html">Full notice</a>.'
        "</div>"
    )


def write_practical_access(snap: dict) -> None:
    write(
        SITE / "practical-access.html",
        page_shell(
            "Practical access — Targeted Therapy Explorer",
            0,
            snap,
            page_body(),
            crumbs(
                [("index.html", "Home"), ("practical-access.html", "Practical access")],
                0,
            ),
            full_notice=False,
            custom_notice=merged_notice(snap),
        ),
    )
