import os
import csv
import re
import sys
import time
from collections import Counter

# ==============================================================================
# GRAMASETU AI - DATASET AUDIT AND QUALITY CLASSIFICATION PIPELINE
# ==============================================================================

SOURCE_FILE = "gramasetu_rural_commerce (augmented) (1).csv"
OUTPUT_DIR = "gramasetu_audit_output"
BATCH_SIZE = 1000

# ------------------------------------------------------------------------------
# 1. GEOGRAPHIC & ENTITY PATTERNS
# ------------------------------------------------------------------------------

FOREIGN_COUNTRIES = [
    'kenya', 'uganda', 'ghana', 'nigeria', 'tanzania', 'ethiopia', 'rwanda',
    'zimbabwe', 'zambia', 'malawi', 'mozambique', 'senegal', 'mali', 'sudan',
    'queensland', 'australia', 'azerbaijan', 'baku', 'california', 'texas',
    'florida', 'united states', 'usa', 'united kingdom', 'uk', 'london',
    'canada', 'germany', 'france', 'italy', 'spain', 'brazil', 'argentina',
    'colombia', 'mexico', 'china', 'japan', 'indonesia', 'vietnam', 'thailand',
    'philippines', 'egypt', 'south africa', 'johannesburg', 'nairobi', 'lagos',
    'accra', 'kampala', 'harare', 'lusaka', 'bida', 'kogi', 'nasarawa', 'nyeri',
    'keana', 'fao'
]

FOREIGN_CURRENCIES_TERMS = [
    r'\bghs\b', r'\bzar\b', r'\bkes\b', r'\bngn\b', r'\busd\b', r'\beur\b',
    r'\baud\b', r'\bcad\b', r'\bshilling\b', r'\bcedi\b', r'\bnaira\b', r'\brand\b',
    r'snapscan', r'mtn momo', r'm-pesa', r'mpesa', r'msingiai', r'hazina'
]

KARNATAKA_DISTRICTS_CITIES = [
    'karnataka', 'bengaluru', 'bangalore', 'mysore', 'mysuru', 'hubli', 'dharwad',
    'belagavi', 'belgaum', 'hassan', 'mandya', 'tumkur', 'tumakuru', 'shivamogga',
    'shimoga', 'ballari', 'bellary', 'udupi', 'dakshina kannada', 'uttara kannada',
    'gulbarga', 'kalaburagi', 'raichur', 'koppal', 'gadag', 'bagalkot', 'bijapur',
    'vijayapura', 'chikkamagaluru', 'kodagu', 'coorg', 'chamarajanagar',
    'chikkaballapur', 'kolar', 'haveri', 'yadgir', 'ramanagara', 'davangere',
    'channapatna', 'ilkal', 'navalgund', 'tiptur', 'sirsi', 'shiggaon'
]

INDIA_OTHER_STATES = [
    'india', 'indian', 'telangana', 'andhra', 'andhra pradesh', 'tamil nadu',
    'kerala', 'maharashtra', 'punjab', 'haryana', 'uttar pradesh', 'bihar',
    'odisha', 'orissa', 'west bengal', 'bengal', 'rajasthan', 'gujarat',
    'madhya pradesh', 'jharkhand', 'chhattisgarh', 'assam', 'delhi', 'himachal',
    'uttarakhand', 'jammu', 'kashmir', 'mahabubnagar', 'gurdaspur', 'keonjhar',
    'ranchi', 'patna', 'pune', 'nagpur', 'nashik', 'aurangabad', 'amravati'
]

# ------------------------------------------------------------------------------
# 2. MISMATCH DOMAIN PATTERNS
# ------------------------------------------------------------------------------

MATH_PATTERNS = [
    r'\\left\\{', r'\\leqslant', r'\\geqslant', r'\\begin\{array\}',
    r'\\sin\b', r'\\cos\b', r'\\tan\b', r'\\int\b', r'\\sum_\{',
    r'\bderivative\b', r'\binequalit', r'\bpolynomial\b', r'\bmatrix\b',
    r'\btaylor series\b', r'triangle with the vertices', r'\beigenvalue\b',
    r'\bcalculus\b', r'system of inequalities', r'function:\s*let\s*f\(x\)'
]

CHEM_PATTERNS = [
    r'\bmolecular weight\b', r'\bmolecular formula\b', r'\biupac\b',
    r'\bcarbamate chloride\b', r'c\d+h\d+[a-z0-9]*', r'\bmethylazanium\b',
    r'\bsynthesis of\b', r'\bchemical compound with molecular formula\b',
    r'\bnmr spectra\b', r'\bchemical structure\b', r'piperidin-1-ium'
]

TECH_CORP_PATTERNS = [
    r'digital krishna', r'krishna-inspired ai companion',
    r'corporate newsletter', r'newsletter_subscription', r'activate a vosa',
    r'intel falls 10%', r'q2 results: \$', r'intel corporation q2',
    r'computer mice\b', r'nancy pelosi', r'donald trump', r'spectre v2',
    r'arm architecture', r'harvard university', r'canceling order \{\{',
    r'si unit would be most appropriate', r'wealthiest country in the world',
    r'francophone african literature'
]

PLANTVILLAGE_PATTERNS = [
    r'raw/color/', r'jr hl \d+', r'r\.s hl \d+', r'plantvillage',
    r'unconfirmed condition \(visual data inaccessible\)',
    r'plant leaf based on the following\s*sample metadata identifier',
    r'sample metadata identifier:\s*.*copy on raw',
    r'raw/color/[a-zA-Z_]+\([a-zA-Z_]+\)'
]

SYNTHETIC_NONSENSE_PATTERNS = [
    r'bulk purchase of banks\b',
    r'bulk purchase of whistles\b',
    r'bulk purchase of sample bags\b',
    r'organize the vault\. draft the rate'
]

UNSAFE_PATTERNS = [
    r'\bmonocrotophos\b', r'\bendosulfan\b', r'\bddt\b', r'\bparaquat\b',
    r'mix pesticides without protective gear', r'drink pesticide'
]

# ------------------------------------------------------------------------------
# 3. CORE GRAMASETU USE CASE PATTERNS
# ------------------------------------------------------------------------------

USE_CASE_PATTERNS = {
    "5.1 Kirana inventory management": [
        r'\bkirana\b', r'\bvillage store\b', r'\brural grocery\b', r'\bfmcg inventory\b',
        r'\bstock replenishment\b', r'\bdead stock\b', r'\bseasonal stock\b',
        r'\bcredit ledger\b', r'\bkhata\b', r'\bmargin optimization\b', r'\bdistributor terms\b',
        r'\bstockout\b', r'\breorder point\b', r'\bwholesale margin\b', r'\bretail shelf\b'
    ],
    "5.2 Group buying and bulk purchases": [
        r'\bgroup buying\b', r'\bbulk purchase\b', r'\bbulk-buy\b', r'\bbulk procurement\b',
        r'\bdemand aggregation\b', r'\bcollective purchase\b', r'\bcollective procurement\b',
        r'\bvolume discount\b', r'\btiered pricing\b', r'\bshared procurement\b',
        r'\bwholesale discount\b', r'\bcluster order\b', r'\bjoint order\b'
    ],
    "5.3 Affordable transportation and freight": [
        r'\bfreight consolidation\b', r'\bshared freight\b', r'\brural logistics\b',
        r'\breturn load\b', r'\bmilk run\b', r'\bload aggregation\b', r'\bshared tempo\b',
        r'\btractor freight\b', r'\btransport cost reduction\b', r'\blast-mile delivery\b',
        r'\bfeeder route\b', r'\bhaulage\b', r'\bdispatch schedule\b'
    ],
    "6.1 Farmer market access": [
        r'\bfarmer market\b', r'\bmandi\b', r'\bapmc\b', r'\be-nam\b',
        r'\bcollective crop sale\b', r'\bproduce aggregation\b', r'\bfpo\b',
        r'\bfarmer producer company\b', r'\bfarmer producer organization\b',
        r'\bdistress sale\b', r'\bpost-harvest storage\b', r'\bcold storage aggregation\b',
        r'\bdirect market linkage\b', r'\bfarm gate price\b', r'\bminimum support price\b',
        r'\bmsp\b', r'\byard price\b'
    ],
    "7.1 Artisan market access": [
        r'\bartisan\b', r'\bhandicraft\b', r'\bweaver\b', r'\bhandloom\b',
        r'\bcraft cluster\b', r'\bchannapatna\b', r'\bilkal\b', r'\bterracotta\b',
        r'\bwoodcraft\b', r'\bpottery\b', r'\braw material procurement for artisans\b',
        r'\bfair price marketing\b', r'\bcollective craft\b'
    ],
    "8.1 Women's SHG management and fulfilment": [
        r'women\'?s? shg', r'\bself[\s-]help group\b', r'\bshg cluster\b',
        r'\bshg federation\b', r'\bmicro-enterprise\b', r'\bcollective production\b',
        r'\bincense sticks\b', r'\bbio-briquettes\b', r'\bvalue addition\b',
        r'\bfood processing shg\b', r'\bpapad making\b', r'\bpickle making\b',
        r'\bshg group purchase\b', r'\blivelihood collective\b', r'\bnrlm\b', r'\bsanjeevini\b'
    ],
    "8.2 Rural youth employment": [
        r'\brural youth\b', r'\bvillage entrepreneur\b', r'\bdelivery agent\b',
        r'\bgramasetu champion\b', r'\bvillage champion\b', r'\bmicro-warehousing agent\b',
        r'\brural gig\b', r'\byouth employment\b', r'\byouth livelihood\b',
        r'\brural aggregation coordinator\b'
    ]
}

GENERAL_INDIAN_AGRI = [
    r'\bfertilizer\b', r'\burea\b', r'\bdap\b', r'\bnpk\b', r'\bvermicompost\b',
    r'\bsoil testing\b', r'\bkhad\b', r'\bpaddy\b', r'\bragi\b', r'\bmillet\b',
    r'\bsugarcane\b', r'\bcotton\b', r'\bgroundnut\b', r'\bmaize\b', r'\bwheat\b',
    r'\bgram\b', r'\bchickpea\b', r'\bsoybean\b', r'\bkharif\b', r'\brabi\b',
    r'\birrigation\b', r'\bdrip\b', r'\bpest management\b', r'\byield\b',
    r'\bkvk\b', r'\bicar\b', r'\bagriculture\b', r'\bfarmers?\b'
]


def audit_record(row_idx, original_prompt, original_completion, enhanced_prompt, enhanced_completion, reasoning_trace, seen_prompts):
    """
    Audits a single record and returns classification, issue_category, short_explanation, confidence_score, use_case, geography.
    """
    orig_flag = "None"
    
    ep_clean = enhanced_prompt.strip()
    ec_clean = enhanced_completion.strip()
    full_text = f"{ep_clean} {ec_clean}".lower()
    ep_lower = ep_clean.lower()
    ec_lower = ec_clean.lower()
    
    # Check 1: Empty or blank content
    if not ep_clean or not ec_clean:
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Incomplete Answer",
            "short_explanation": "Enhanced prompt or completion is empty or blank.",
            "confidence_score": 0.99,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }
        
    # Check 2: Exact Duplicate Content
    prompt_hash = ep_clean
    if prompt_hash in seen_prompts:
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Duplicate Content",
            "short_explanation": "Exact duplicate of an earlier enhanced prompt in the dataset.",
            "confidence_score": 0.99,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }
    seen_prompts.add(prompt_hash)
    
    # Check 3: Corrupted / Placeholder templates
    if "{{Order Number}}" in ep_clean or "{{Credit Card}}" in ec_clean or "[REDACTED] market" in ep_clean and len(ec_clean) < 100:
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Corrupted Content",
            "short_explanation": "Unresolved template variable or corrupted placeholder token.",
            "confidence_score": 0.98,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }
        
    # Check 4: PlantVillage image metadata path without image data
    if any(re.search(p, full_text) for p in PLANTVILLAGE_PATTERNS):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Corrupted Content",
            "short_explanation": "Synthetic PlantVillage prompt referencing image file path with no visual data.",
            "confidence_score": 0.98,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }
        
    # Check 5: Nonsensical synthetic prompt templates
    if any(re.search(p, full_text) for p in SYNTHETIC_NONSENSE_PATTERNS):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Irrelevant Subject",
            "short_explanation": "Synthetic template artifact with nonsensical business scenario.",
            "confidence_score": 0.97,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }
        
    # Check 6: Mathematics / Calculus / Geometry
    if any(re.search(p, full_text) for p in MATH_PATTERNS):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Irrelevant Subject",
            "short_explanation": "Mathematics, calculus, geometry, or algebraic equation problem.",
            "confidence_score": 0.99,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }

    # Check 7: Chemistry / Pharmacology
    if any(re.search(p, full_text) for p in CHEM_PATTERNS):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Irrelevant Subject",
            "short_explanation": "Chemical synthesis, pharmacology, or molecular nomenclature.",
            "confidence_score": 0.99,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }

    # Check 8: Generic Tech / Corporate / IT / General Trivia
    if any(re.search(p, full_text) for p in TECH_CORP_PATTERNS):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Irrelevant Subject",
            "short_explanation": "Unrelated topic: corporate IT, US stock markets, hardware, or persona bot.",
            "confidence_score": 0.99,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }

    # Check 9: Unsafe recommendations
    if any(re.search(p, full_text) for p in UNSAFE_PATTERNS):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Unsafe Recommendation",
            "short_explanation": "Advises hazardous handling or banned chemical without required safety constraints.",
            "confidence_score": 0.92,
            "use_case": "None / Out of Scope",
            "geography": "None / Unspecified"
        }

    # Determine Geography
    has_karnataka = any(loc in full_text for loc in KARNATAKA_DISTRICTS_CITIES)
    has_india_other = any(loc in full_text for loc in INDIA_OTHER_STATES)
    has_foreign_ec = any(c in ec_lower for c in FOREIGN_COUNTRIES) or any(re.search(p, ec_lower) for p in FOREIGN_CURRENCIES_TERMS)
    has_foreign_ep = any(c in ep_lower for c in FOREIGN_COUNTRIES) or any(re.search(p, ep_lower) for p in FOREIGN_CURRENCIES_TERMS)
    
    geography = "None / Unspecified"
    if has_karnataka:
        geography = "Karnataka"
    elif has_india_other:
        geography = "India - Other"
    elif has_foreign_ep or has_foreign_ec:
        geography = "Foreign"

    # Check 10: Prompt-Completion Mismatch (Karnataka/India prompt with Foreign completion)
    if (has_karnataka or "kirana" in ep_lower or "gramasetu" in ep_lower or "shg" in ep_lower) and has_foreign_ec:
        # Prompt was rewritten to Karnataka or Indian rural commerce, but completion remained foreign
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Prompt Completion Mismatch",
            "short_explanation": "Prompt specifies Karnataka/Indian rural context, but completion discusses foreign region or currency.",
            "confidence_score": 0.97,
            "use_case": "None / Out of Scope",
            "geography": "Foreign"
        }

    # Check 11: Foreign Location Mismatch (both prompt and completion foreign, or completion strictly foreign)
    if has_foreign_ec and not has_karnataka:
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Foreign Location Mismatch",
            "short_explanation": "Content is specific to foreign countries, regions, or currencies outside India.",
            "confidence_score": 0.96,
            "use_case": "None / Out of Scope",
            "geography": "Foreign"
        }

    if has_foreign_ep and not (has_karnataka or has_india_other):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Foreign Location Mismatch",
            "short_explanation": "Prompt context is rooted in foreign geography outside India.",
            "confidence_score": 0.96,
            "use_case": "None / Out of Scope",
            "geography": "Foreign"
        }

    # Identify matching GramaSetu core use cases
    matched_use_cases = []
    for uc_name, patterns in USE_CASE_PATTERNS.items():
        if any(re.search(pat, full_text) for pat in patterns):
            matched_use_cases.append(uc_name)

    primary_use_case = matched_use_cases[0] if matched_use_cases else "None / Out of Scope"

    # Check 12: Core GramaSetu relevance
    # Criteria: Aligned with core use cases, Indian or Karnataka geography, substantive response
    is_core_use_case = len(matched_use_cases) > 0
    is_rural_commerce = any(term in full_text for term in [
        'gramasetu', 'kirana', 'group buying', 'bulk purchase', 'bulk-buy',
        'demand aggregation', 'shg', 'self help group', 'self-help group',
        'rural logistics', 'freight consolidation', 'artisan', 'handicraft',
        'channapatna', 'mandi price', 'apmc', 'fpo', 'village cluster',
        'rural commerce', 'village entrepreneur', 'rural youth'
    ])
    
    # Incomplete text check (very short completion)
    if len(ec_clean) < 120:
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "MISMATCH",
            "issue_category": "Incomplete Answer",
            "short_explanation": "Completion is excessively brief or incomplete for an operational AI response.",
            "confidence_score": 0.92,
            "use_case": primary_use_case,
            "geography": geography
        }

    # RELEVANT: Explicit GramaSetu core use case + Indian/Karnataka context
    if is_core_use_case and is_rural_commerce and (has_karnataka or has_india_other):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "RELEVANT",
            "issue_category": "None",
            "short_explanation": f"High-quality operational record directly supporting {primary_use_case}.",
            "confidence_score": 0.95 if has_karnataka else 0.88,
            "use_case": primary_use_case,
            "geography": geography
        }

    # If it has core use case keywords without explicit state mention, but has clear Indian rural commerce context:
    if is_core_use_case and any(term in full_text for term in ['gramasetu', 'kirana', 'group buying', 'shg', 'mandi', 'fpo', 'channapatna', 'ilkal']):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "RELEVANT",
            "issue_category": "None",
            "short_explanation": f"Grounded rural commerce record supporting {primary_use_case}.",
            "confidence_score": 0.86,
            "use_case": primary_use_case,
            "geography": geography if geography != "None / Unspecified" else "India - General Rural"
        }

    # Check 13: General Indian Agriculture / Agronomy / Livelihoods -> NEEDS_REVIEW
    is_indian_agri = any(re.search(pat, full_text) for pat in GENERAL_INDIAN_AGRI)
    if is_indian_agri and (has_karnataka or has_india_other):
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "NEEDS_REVIEW",
            "issue_category": "Factual Uncertainty",
            "short_explanation": "Agronomic / crop management guidance requiring local KVK or agronomic validation; not directly in primary commerce use cases.",
            "confidence_score": 0.82,
            "use_case": "General Indian Agriculture / Agronomy",
            "geography": geography
        }

    if is_indian_agri:
        return {
            "row_index": row_idx,
            "original_flag": orig_flag,
            "classification": "NEEDS_REVIEW",
            "issue_category": "Factual Uncertainty",
            "short_explanation": "General agricultural query requiring local agronomic / domain validation before deployment.",
            "confidence_score": 0.78,
            "use_case": "General Indian Agriculture / Agronomy",
            "geography": geography
        }

    # Check 14: Remaining records -> Other Quality Issue or Irrelevant Subject
    # If it doesn't match agriculture, rural commerce, or any use case, it's MISMATCH (Irrelevant Subject)
    return {
        "row_index": row_idx,
        "original_flag": orig_flag,
        "classification": "MISMATCH",
        "issue_category": "Irrelevant Subject",
        "short_explanation": "General or off-topic content unrelated to rural FMCG, logistics, or GramaSetu use cases.",
        "confidence_score": 0.94,
        "use_case": "None / Out of Scope",
        "geography": geography
    }
