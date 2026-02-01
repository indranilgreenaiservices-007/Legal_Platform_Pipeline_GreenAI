# WORKFLOW DIAGRAM

## 📊 Complete Workflow

```
┌─────────────────────────────────────────────────────────────┐
│                    STEP 1: CREATE PDFs                      │
│                                                             │
│  Script: 1_create_legal_pdfs.py                            │
│                                                             │
│  Legal Text → reportlab → PDF Files → Save to Raw-Files/   │
│                                                             │
│  Creates:                                                   │
│    ├── court_judgment_001.pdf                              │
│    ├── nda_contract_002.pdf                                │
│    ├── patent_application_003.pdf                          │
│    ├── employment_offer_004.pdf                            │
│    └── real_estate_lease_005.pdf                           │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                  STEP 2: PROCESS PDFs                       │
│                                                             │
│  Script: 2_process_legal_pdfs.py                           │
│                                                             │
│  For each PDF in Raw-Files/:                               │
│    ↓                                                        │
│  ┌──────────────────────────────────────┐                  │
│  │ 1. Extract Text (PyPDF2)            │                  │
│  │    PDF → Raw Text                    │                  │
│  └──────────────────────────────────────┘                  │
│    ↓                                                        │
│  ┌──────────────────────────────────────┐                  │
│  │ 2. Chunk Text                        │                  │
│  │    Break into ~1024 token chunks     │                  │
│  │    Example: 10 chunks per document   │                  │
│  └──────────────────────────────────────┘                  │
│    ↓                                                        │
│  ┌──────────────────────────────────────┐                  │
│  │ 3. Classify Each Chunk               │                  │
│  │    Use BART-MNLI model               │                  │
│  │    Chunk 1 → "Litigation"            │                  │
│  │    Chunk 2 → "Litigation"            │                  │
│  │    Chunk 3 → "Contracts"             │                  │
│  └──────────────────────────────────────┘                  │
│    ↓                                                        │
│  ┌──────────────────────────────────────┐                  │
│  │ 4. Majority Vote                     │                  │
│  │    Count: Litigation=8, Contracts=2  │                  │
│  │    Result: "Litigation & Disputes"   │                  │
│  └──────────────────────────────────────┘                  │
│    ↓                                                        │
│  ┌──────────────────────────────────────┐                  │
│  │ 5. Extract Entities (spaCy NER)      │                  │
│  │    Persons: ["Abdul Khader", ...]    │                  │
│  │    Organizations: ["Supreme Court"]  │                  │
│  │    Dates: ["30 April 1953"]          │                  │
│  │    Locations: ["Mysore"]             │                  │
│  └──────────────────────────────────────┘                  │
│    ↓                                                        │
│  ┌──────────────────────────────────────┐                  │
│  │ 6. Extract Metadata (Regex)          │                  │
│  │    Case name, court, judge, etc.     │                  │
│  └──────────────────────────────────────┘                  │
│    ↓                                                        │
│  ┌──────────────────────────────────────┐                  │
│  │ 7. Build JSON Object                 │                  │
│  │    Combine all extracted data        │                  │
│  └──────────────────────────────────────┘                  │
│                                                             │
│  Repeat for all PDFs...                                    │
│                                                             │
│  Save all results → processed_legal_data.json              │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Directory Structure

```
Your-Directory/
│
├── 1_create_legal_pdfs.py          ← Run this FIRST
├── 2_process_legal_pdfs.py         ← Run this SECOND
├── requirements.txt                ← Install with pip
├── SIMPLE_README.md                ← Documentation
│
├── Raw-Files/                      ← Created by Script 1
│   ├── court_judgment_001.pdf      (Court case)
│   ├── nda_contract_002.pdf        (NDA agreement)
│   ├── patent_application_003.pdf  (Patent)
│   ├── employment_offer_004.pdf    (Job offer)
│   └── real_estate_lease_005.pdf   (Lease)
│
└── processed_legal_data.json       ← Created by Script 2
```

## 🎯 Data Flow

```
Input (PDF)
    ↓
Raw Text (string)
    ↓
Chunks (list of strings)
    ↓
Classifications (list of categories)
    ↓
Majority Vote (single category)
    ↓
Entities (dict of lists)
    ↓
Metadata (dict)
    ↓
JSON Object (dict)
    ↓
Output File (JSON)
```

## 🔄 Example: Processing One Document

```
┌─────────────────────────────────────────────────────────┐
│ INPUT: court_judgment_001.pdf                           │
└─────────────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│ STEP 1: Extract Text                                    │
│ "Abdul Khader and Others v State of Mysore             │
│  Supreme Court of India..."                             │
│  (1,523 characters)                                     │
└─────────────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│ STEP 2: Chunk Text                                      │
│ Chunk 1: "Abdul Khader and Others v State..."          │
│ Chunk 2: "The facts of the case are..."                │
│ Chunk 3: "After careful consideration..."              │
│ (3 chunks total)                                        │
└─────────────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│ STEP 3: Classify Chunks                                 │
│ Chunk 1 → "Litigation & Disputes"                       │
│ Chunk 2 → "Litigation & Disputes"                       │
│ Chunk 3 → "Litigation & Disputes"                       │
└─────────────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│ STEP 4: Majority Vote                                   │
│ Litigation & Disputes: 3 votes (100%)                   │
│ → Final: "Litigation & Disputes"                        │
└─────────────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│ STEP 5: Extract Entities                                │
│ Persons: ["Abdul Khader", "Vivian Bose", "Rama Rao"]   │
│ Organizations: ["Supreme Court of India"]               │
│ Dates: ["30 April 1953", "15th January 1951"]          │
│ Locations: ["Mysore"]                                   │
│ Case Numbers: ["Crl. 24 of 1952"]                      │
└─────────────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│ STEP 6: Extract Metadata                                │
│ case_name: "Abdul Khader v State of Mysore"            │
│ court: "Supreme Court of India"                         │
│ judge: "Justice VIVIAN BOSE"                            │
│ case_number: "Crl. 24 of 1952"                         │
└─────────────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────┐
│ OUTPUT: JSON Object                                     │
│ {                                                       │
│   "id": "court_judgment_001",                          │
│   "domain": "Litigation & Disputes",                   │
│   "meta_data": {                                       │
│     "case_name": "Abdul Khader v State of Mysore",    │
│     "court": "Supreme Court of India",                 │
│     "entities": {...},                                 │
│     ...                                                │
│   },                                                   │
│   ...                                                  │
│ }                                                      │
└─────────────────────────────────────────────────────────┘
```

## 🚦 Quick Start Commands

```bash
# Setup (one time)
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Run workflow
python 1_create_legal_pdfs.py   # Creates PDFs
python 2_process_legal_pdfs.py  # Processes to JSON

# View output
cat processed_legal_data.json
```

## ✅ Success Indicators

After Script 1:
- ✅ `Raw-Files/` folder exists
- ✅ 5 PDF files created
- ✅ Each PDF is 1-3 pages

After Script 2:
- ✅ `processed_legal_data.json` exists
- ✅ JSON contains 5 objects (one per PDF)
- ✅ Each object has domain, entities, metadata
- ✅ File size: ~50-100 KB
