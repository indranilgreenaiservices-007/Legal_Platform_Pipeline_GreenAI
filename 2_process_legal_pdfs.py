
"""
Script 2: Process Legal Documents
Reads PDFs from 'Raw-Files' folder, extracts text, classifies, extracts entities,
and saves structured data as JSON
"""

import os
import json
import re
from pathlib import Path
from collections import Counter
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# PDF and OCR libraries
import PyPDF2
from PIL import Image
import pytesseract

# NLP libraries
from transformers import pipeline
import spacy
import torch

# Load spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except:
    print("  spaCy model not found. Run: python -m spacy download en_core_web_sm")
    nlp = None


class LegalDocumentProcessor:
    """Process legal documents and extract structured data"""
    
    # Legal categories
    LEGAL_CATEGORIES = {
        "Transactional & Contracts": "Agreements, NDAs, MSAs, amendments",
        "Litigation & Disputes": "Court cases, judgments, appeals, pleadings",
        "Corporate Governance": "Bylaws, board minutes, shareholder agreements",
        "Regulatory & Compliance": "SEC filings, audit reports, compliance docs",
        "Intellectual Property": "Patents, trademarks, licensing agreements",
        "Employment & Labor": "Offer letters, employment contracts",
        "Real Estate & Property": "Leases, deeds, mortgages",
        "Finance & Banking": "Loan agreements, credit facilities"
    }
    
    def __init__(self):
        """Initialize the processor"""
        print(" Initializing Legal Document Processor...\n")
        
        # Load BART classifier
        print(" Loading BART-MNLI classifier...")
        self.classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli",
            device=0 if torch.cuda.is_available() else -1
        )
        print("    Classifier loaded\n")
        
        # Load spaCy NER
        if nlp:
            self.nlp = nlp
            print(" spaCy NER model loaded\n")
        else:
            self.nlp = None
            print("  spaCy not available - NER will be limited\n")
    
    def extract_text_from_pdf(self, pdf_path):
        """Extract text from PDF file"""
        text = ""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            print(f"     Error extracting PDF: {e}")
        
        return text.strip()
    
    def chunk_text(self, text, chunk_size=1024):
        """Break text into chunks (~1024 tokens)"""
        words = text.split()
        words_per_chunk = int(chunk_size * 0.75)  # ~1 token ≈ 0.75 words
        
        chunks = []
        for i in range(0, len(words), words_per_chunk):
            chunk = ' '.join(words[i:i + words_per_chunk])
            if chunk.strip():
                chunks.append(chunk)
        
        return chunks
    
    def classify_chunk(self, chunk):
        """Classify a single chunk"""
        categories = list(self.LEGAL_CATEGORIES.keys())
        
        try:
            result = self.classifier(
                chunk[:1000],
                candidate_labels=categories,
                multi_label=False
            )
            return result['labels'][0]
        except Exception as e:
            print(f"    Classification error: {e}")
            return "Unknown"
    
    def classify_document(self, text):
        """Classify document using majority voting"""
        chunks = self.chunk_text(text, chunk_size=1024)
        
        if not chunks:
            return "Unknown", {}
        
        # Classify each chunk (limit to first 10 for speed)
        classifications = []
        for chunk in chunks[:10]:
            category = self.classify_chunk(chunk)
            classifications.append(category)
        
        # Majority vote
        vote_counts = Counter(classifications)
        majority_category = vote_counts.most_common(1)[0][0]
        
        return majority_category, dict(vote_counts)
    
    def extract_entities(self, text):
        """Extract named entities using spaCy"""
        if not self.nlp:
            return {
                'persons': [],
                'organizations': [],
                'dates': [],
                'locations': [],
                'case_numbers': []
            }
        
        # Limit text for performance
        doc = self.nlp(text[:10000])
        
        entities = {
            'persons': [],
            'organizations': [],
            'dates': [],
            'locations': [],
            'case_numbers': []
        }
        
        for ent in doc.ents:
            if ent.label_ == 'PERSON':
                entities['persons'].append(ent.text)
            elif ent.label_ == 'ORG':
                entities['organizations'].append(ent.text)
            elif ent.label_ == 'DATE':
                entities['dates'].append(ent.text)
            elif ent.label_ in ['GPE', 'LOC']:
                entities['locations'].append(ent.text)
        
        # Extract case numbers using regex
        case_patterns = [
            r'\b(?:Crl\.|Civil|Appeal|Case No\.?|C\.A\.|W\.P\.|SLP)\s*[\d/]+(?:\s+of\s+\d{4})?\b',
            r'Application Number:\s*([A-Z]{2}\s*\d{4}/\d+)',
        ]
        for pattern in case_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            entities['case_numbers'].extend(matches)
        
        # Remove duplicates
        for key in entities:
            entities[key] = list(set(entities[key]))
        
        return entities
    
    def extract_metadata(self, text, entities):
        """Extract legal metadata"""
        metadata = {
            'case_name': None,
            'court': None,
            'date': None,
            'judge': None,
            'parties': [],
            'case_number': None,
            'contract_parties': []
        }
        
        # Extract court name
        court_patterns = [
            r'(Supreme Court of [A-Z][a-z]+)',
            r'(High Court of [A-Z][a-z]+)',
            r'([A-Z][a-z]+ High Court)',
        ]
        for pattern in court_patterns:
            match = re.search(pattern, text)
            if match:
                metadata['court'] = match.group(1)
                break
        
        # Extract case name (v or vs)
        case_pattern = r'([A-Z][A-Za-z\s&,\.]+)\s+v\.?\s+([A-Z][A-Za-z\s&,\.]+)'
        match = re.search(case_pattern, text[:1000])
        if match:
            metadata['case_name'] = f"{match.group(1).strip()} v {match.group(2).strip()}"
        
        # Extract judge
        judge_pattern = r'(?:Justice|Judge|J\.)\s+([A-Z][A-Z\s\.]+)'
        match = re.search(judge_pattern, text)
        if match:
            metadata['judge'] = match.group(0).strip()
        
        # Use extracted entities
        if entities['dates']:
            metadata['date'] = entities['dates'][0]
        if entities['case_numbers']:
            metadata['case_number'] = entities['case_numbers'][0]
        if entities['persons']:
            metadata['parties'] = entities['persons'][:5]
        
        # Extract contract parties
        between_pattern = r'BETWEEN[:\s]+([^\n]+)\s+AND[:\s]+([^\n]+)'
        match = re.search(between_pattern, text, re.IGNORECASE)
        if match:
            metadata['contract_parties'] = [match.group(1).strip(), match.group(2).strip()]
        
        return metadata
    
    def process_document(self, pdf_path):
        """Process a single PDF document"""
        filename = Path(pdf_path).name
        doc_id = Path(pdf_path).stem
        
        print(f"\n{'='*60}")
        print(f" Processing: {filename}")
        print(f"{'='*60}")
        
        # Extract text
        print("1️  Extracting text from PDF...")
        text = self.extract_text_from_pdf(pdf_path)
        
        if not text or len(text) < 50:
            print("    Failed to extract sufficient text")
            return None
        
        print(f"    Extracted {len(text)} characters")
        
        # Classify
        print("\n2️  Classifying document...")
        category, votes = self.classify_document(text)
        print(f"    Category: {category}")
        print(f"    Votes: {votes}")
        
        # Extract entities
        print("\n3️  Extracting entities...")
        entities = self.extract_entities(text)
        total_entities = sum(len(v) for v in entities.values())
        print(f"    Found {total_entities} entities")
        
        # Extract metadata
        print("\n4  Extracting metadata...")
        metadata = self.extract_metadata(text, entities)
        print(f"    Metadata extracted")
        
        # Build output
        result = {
            "id": doc_id,
            "filename": filename,
            "domain": category,
            "content": text[:3000] + "..." if len(text) > 3000 else text,
            "meta_data": {
                **metadata,
                "category": category,
                "classification_votes": votes,
                "entities": entities
            },
            "processing_info": {
                "processed_at": datetime.now().isoformat(),
                "text_length": len(text),
                "chunks_analyzed": len(self.chunk_text(text, 1024)),
                "entity_count": total_entities
            }
        }
        
        print("\n Processing complete!")
        return result


def main():
    """Main function to process all PDFs"""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║   LEGAL DOCUMENT PROCESSOR                               ║
    ║   Extract and Process PDF Documents                      ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    # Input and output paths
    input_dir = Path("./Raw-Files-2")
    output_file = Path("./processed_legal_data_2.json")
    
    # Check if input directory exists
    if not input_dir.exists():
        print(f" Input directory not found: {input_dir.absolute()}")
        print("\n Run script 1 first: python 1_create_legal_pdfs.py")
        return
    
    # Find all PDF files
    pdf_files = list(input_dir.glob("*.pdf"))
    
    if not pdf_files:
        print(f" No PDF files found in: {input_dir.absolute()}")
        return
    
    print(f" Input Directory: {input_dir.absolute()}")
    print(f" Found {len(pdf_files)} PDF files\n")
    
    # Initialize processor
    processor = LegalDocumentProcessor()
    
    # Process each file
    results = []
    for i, pdf_path in enumerate(pdf_files, 1):
        print(f"\n[Document {i}/{len(pdf_files)}]")
        
        try:
            result = processor.process_document(pdf_path)
            if result:
                results.append(result)
        except Exception as e:
            print(f" Error: {e}")
            continue
    
    # Save results to JSON
    print(f"\n{'='*60}")
    print(" Saving results to JSON...")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f" Saved: {output_file.absolute()}")
    
    # Summary
    print(f"\n{'='*60}")
    print(" PROCESSING SUMMARY")
    print(f"{'='*60}")
    print(f" Successfully processed: {len(results)}/{len(pdf_files)} documents")
    print(f" Output file: {output_file.absolute()}")
    
    # Category breakdown
    print("\n Documents by Category:")
    category_counts = Counter(r['domain'] for r in results)
    for category, count in sorted(category_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"   • {category}: {count}")
    
    print(f"\n{'='*60}")
    print(" DONE!")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
