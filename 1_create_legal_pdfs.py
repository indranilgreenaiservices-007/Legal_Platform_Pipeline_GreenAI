
"""
Script 1: Create Sample Legal Documents
Creates PDF files with legal text and saves them in 'Raw-Files' folder
"""

import os
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import textwrap


# Sample legal documents text
LEGAL_DOCUMENTS = {
    "court_judgment_001.pdf": """
Abdul Khader and Others v State of Mysore
Supreme Court of India
30 April 1953
Appeal Crl. 24 of 1952

JUDGMENT

The Judgment was delivered by VIVIAN BOSE, J.

This is an appeal against conviction under Section 302 of the Indian Penal Code. 
The appellants were convicted by the Sessions Judge and sentenced to death. 
The High Court confirmed the conviction and sentence.

FACTS OF THE CASE:
On the night of 15th January 1951, the deceased Rama Rao was found dead in his house 
at 45 Market Street, Mysore. The prosecution case is that the appellants Abdul Khader, 
Mohammed Ali, and Ismail Khan entered the house with intention to commit robbery.
When the deceased resisted, they attacked him with a knife causing fatal injuries.

EVIDENCE:
1. Recovery of the murder weapon from the house of the first appellant
2. Testimony of eye-witness Abdul Rahman who saw the appellants fleeing the scene
3. Medical evidence showing death due to multiple stab wounds to the chest
4. Fingerprint evidence linking the appellants to the crime scene

LEGAL ARGUMENTS:
The defense counsel argued that the evidence was circumstantial and insufficient
for conviction. However, the prosecution successfully established a clear chain
of events linking the appellants to the crime.

CONCLUSION:
After careful consideration of the evidence presented, we find that the prosecution 
has proved its case beyond reasonable doubt. The conviction under Section 302 IPC 
is upheld. However, considering the age of the appellants (all below 25 years) and 
the lack of prior criminal record, we reduce the sentence from death to life imprisonment.

Appeal partly allowed. Sentence modified to life imprisonment.

Dated: 30th April 1953
Signed: Justice Vivian Bose
Supreme Court of India
    """,
    
    "nda_contract_002.pdf": """
NON-DISCLOSURE AGREEMENT

This Non-Disclosure Agreement (the "Agreement") is entered into as of January 15, 2024

BETWEEN:
TechCorp Innovations Inc.
A Delaware corporation
Registered Office: 1500 Innovation Drive, San Francisco, CA 94102
("Disclosing Party")

AND:
DataSolutions LLC
A California limited liability company  
Registered Office: 2800 Tech Boulevard, Los Angeles, CA 90001
("Receiving Party")

RECITALS:
WHEREAS, the Disclosing Party possesses certain confidential and proprietary 
information relating to its artificial intelligence software platform, machine 
learning algorithms, and related business operations;

WHEREAS, the Receiving Party desires to receive such confidential information 
for the purpose of evaluating a potential business relationship, partnership, 
or investment opportunity;

NOW, THEREFORE, in consideration of the mutual covenants and agreements 
contained herein, and for other good and valuable consideration, the receipt 
and sufficiency of which are hereby acknowledged, the parties agree as follows:

1. DEFINITION OF CONFIDENTIAL INFORMATION
"Confidential Information" means any data or information that is proprietary 
to the Disclosing Party and not generally known to the public, including but 
not limited to:
   (a) Trade secrets, source code, object code, algorithms, and software architecture
   (b) Business plans, strategies, financial information, and projections
   (c) Customer lists, supplier information, and pricing data
   (d) Technical specifications, designs, prototypes, and research data
   (e) Marketing plans and strategies

2. OBLIGATIONS OF RECEIVING PARTY
The Receiving Party agrees to:
   (a) Hold and maintain the Confidential Information in strict confidence
   (b) Not disclose the Confidential Information to any third parties without 
       prior written consent
   (c) Use the Confidential Information solely for the Purpose stated above
   (d) Protect the Confidential Information with the same degree of care used 
       to protect its own confidential information

3. EXCLUSIONS FROM CONFIDENTIAL INFORMATION
Confidential Information does not include information that:
   (a) Is or becomes publicly available through no breach of this Agreement
   (b) Was rightfully in Receiving Party's possession prior to disclosure
   (c) Is independently developed by Receiving Party
   (d) Is required to be disclosed by law or court order

4. TERM AND TERMINATION
This Agreement shall remain in effect for a period of three (3) years from 
the date of execution. Upon termination, Receiving Party shall return or 
destroy all Confidential Information.

5. REMEDIES
The parties acknowledge that monetary damages may be insufficient for breach 
of this Agreement, and the Disclosing Party shall be entitled to seek 
injunctive relief in addition to all other available remedies.

6. GOVERNING LAW
This Agreement shall be governed by and construed in accordance with the 
laws of the State of Delaware, without regard to its conflict of law principles.

IN WITNESS WHEREOF, the parties have executed this Agreement as of the date 
first written above.

TECHCORP INNOVATIONS INC.          DATASOLUTIONS LLC

By: _____________________          By: _____________________
    John Smith, CEO                    Sarah Johnson, President
    Date: January 15, 2024             Date: January 15, 2024

Witness: Robert Chen               Witness: Maria Garcia
    """,
    
    "patent_application_003.pdf": """
UNITED STATES PATENT AND TRADEMARK OFFICE

APPLICATION FOR PATENT

Application Number: US 2024/123456
Filing Date: February 1, 2024
First Named Inventor: Dr. Emily Chen
Additional Inventors: Dr. Michael Wong, Dr. Sarah Patel
Assignee: QuantumTech Solutions Inc., Santa Clara, CA

TITLE: QUANTUM CRYPTOGRAPHY SYSTEM FOR SECURE DATA TRANSMISSION

ABSTRACT

A quantum cryptography system and method utilizing entangled photon pairs for 
secure key distribution in data communications. The system comprises a quantum 
random number generator, entangled photon source, quantum channel, classical 
authentication channel, and detection apparatus. The invention provides 
information-theoretic security guaranteed by fundamental principles of quantum 
mechanics, making it resistant to computational attacks including those from 
quantum computers.

BACKGROUND OF THE INVENTION

Field of the Invention:
This invention relates generally to cryptographic systems and methods, and more 
particularly to quantum key distribution systems using quantum mechanical 
principles for secure communication.

Description of Related Art:
Traditional public-key cryptography systems rely on computational complexity 
for security. However, with the advent of quantum computers utilizing Shor's 
algorithm, many current encryption schemes including RSA and ECC are vulnerable 
to attack. Quantum key distribution (QKD) offers information-theoretic security 
based on the laws of physics rather than computational assumptions.

Prior art QKD systems such as BB84 protocol have limitations in transmission 
distance, key generation rate, and susceptibility to certain side-channel attacks.

SUMMARY OF THE INVENTION

The present invention provides an improved quantum cryptography system that 
addresses the limitations of prior art. The system includes:

1. A quantum photon source generating polarization-entangled photon pairs
2. A quantum channel for transmitting quantum states over fiber optic cables
3. A classical channel for public communication and authentication  
4. Single-photon detection and measurement apparatus
5. Advanced error correction and privacy amplification protocols

The invention achieves higher key generation rates, extended transmission 
distances, and enhanced security against various attack vectors.

DETAILED DESCRIPTION OF THE INVENTION

Referring to Figure 1, the quantum cryptography system 100 comprises a 
quantum photon source 110, quantum channel 120, classical channel 130, 
detector array 140, and control processor 150.

The photon source 110 generates entangled photon pairs using spontaneous 
parametric down-conversion (SPDC) in a nonlinear beta barium borate (BBO) 
crystal. A pump laser at 405nm wavelength produces degenerate photon pairs 
at 810nm wavelength.

The quantum channel 120 comprises single-mode optical fibers with low loss 
and dispersion characteristics. Photons are transmitted to remote parties 
Alice and Bob who perform measurements in randomly chosen bases.

CLAIMS

What is claimed is:

1. A quantum cryptography system comprising:
   (a) a source of entangled photon pairs utilizing spontaneous parametric 
       down-conversion;
   (b) a quantum channel comprising optical fiber for transmitting quantum states;
   (c) a detector array for single-photon detection; and
   (d) a processor configured to perform quantum key distribution protocol.

2. The system of claim 1, wherein the photon source utilizes a beta barium 
   borate crystal pumped by a 405nm laser.

3. The system of claim 1, further comprising error correction means utilizing 
   cascade protocol or low-density parity-check codes.

4. A method for quantum key distribution comprising:
   (a) generating entangled photon pairs;
   (b) transmitting photons through a quantum channel;
   (c) performing measurements in randomly selected bases;
   (d) comparing basis selections over a classical channel; and
   (e) deriving a secure cryptographic key from correlated measurement results.

Inventors: Dr. Emily Chen, Dr. Michael Wong, Dr. Sarah Patel
Assignee: QuantumTech Solutions Inc.
Filing Date: February 1, 2024
    """,
    
    "employment_offer_004.pdf": """
OFFER LETTER

QuantumTech Solutions Inc.
3500 Innovation Way, Suite 200
Santa Clara, CA 95054
Tel: (408) 555-0100

Date: March 10, 2024

Mr. Michael Anderson
123 Oak Street
San Francisco, CA 94102

Dear Michael,

OFFER OF EMPLOYMENT - SENIOR SOFTWARE ENGINEER

We are pleased to offer you the position of Senior Software Engineer at 
QuantumTech Solutions Inc. We believe your skills and experience will be 
a valuable addition to our team.

POSITION DETAILS:
Title: Senior Software Engineer
Department: Cloud Infrastructure Engineering
Reports to: Vice President of Engineering
Location: Santa Clara, CA (Hybrid - 3 days in office)
Start Date: April 1, 2024

RESPONSIBILITIES:
- Lead development of cloud infrastructure platform and microservices architecture
- Design and implement scalable distributed systems
- Mentor junior and mid-level engineers
- Participate in technical design reviews and architectural decisions
- Collaborate with product management and other engineering teams
- Contribute to technical documentation and best practices

COMPENSATION AND BENEFITS:

Base Salary: $175,000 per year, paid semi-monthly ($7,291.67 per pay period)

Sign-on Bonus: $25,000 (payable within 30 days of start date, subject to 
one-year clawback provision if employment terminates voluntarily)

Equity Compensation: 15,000 stock options with an exercise price equal to 
fair market value on grant date. Options vest over 4 years with a 1-year 
cliff (25% after year one, then monthly vesting thereafter).

Annual Bonus: Eligible for annual performance bonus target of 15% of base 
salary, based on individual and company performance.

Benefits Package:
- Health Insurance: Medical, dental, and vision coverage (company pays 100% 
  of premiums for employee, 75% for dependents)
- 401(k) Retirement Plan with 4% company match
- Paid Time Off: 20 days vacation per year plus 10 company holidays
- Sick Leave: 10 days per year
- Parental Leave: 16 weeks paid parental leave
- Professional Development: $3,000 annual budget for conferences and training
- Remote Work Flexibility: Work from home 2 days per week
- Commuter Benefits: Pre-tax transit and parking benefits
- Life Insurance: Company-paid life insurance (2x annual salary)
- Wellness Programs: Gym membership reimbursement

EMPLOYMENT TERMS:

Employment At-Will: Your employment with QuantumTech Solutions is at-will, 
meaning either you or the company may terminate employment at any time, 
with or without cause or advance notice.

Confidentiality and Proprietary Rights: You will be required to sign our 
standard Employee Confidentiality and Invention Assignment Agreement.

Non-Compete: You agree not to work for direct competitors for 12 months 
following termination in the San Francisco Bay Area.

Background Check: This offer is contingent upon successful completion of 
a background check and verification of your right to work in the United States.

ACCEPTANCE:

To accept this offer, please sign and return this letter by March 20, 2024. 
This offer will expire if not accepted by that date.

We are excited about the possibility of you joining our team and look forward 
to your contributions to QuantumTech Solutions.

Please feel free to contact me if you have any questions.

Sincerely,

Jennifer Martinez
Chief People Officer
QuantumTech Solutions Inc.
Email: jennifer.martinez@quantumtech.com
Phone: (408) 555-0150

ACCEPTANCE:

I, Michael Anderson, accept this offer of employment with the terms and 
conditions stated above.

_______________________     __________
Signature                   Date

_______________________
Print Name
    """,
    
    "real_estate_lease_005.pdf": """
COMMERCIAL LEASE AGREEMENT

This Commercial Lease Agreement ("Lease") is made and entered into on 
January 5, 2024

BETWEEN:

LANDLORD:
Metro Property Holdings LLC
1500 Market Street, Suite 200
Philadelphia, PA 19102
Tax ID: 12-3456789
Contact: Robert Chen, Property Manager
Phone: (215) 555-0100

AND:

TENANT:  
Fresh Brew Coffee Company Inc.
Corporate Headquarters: 100 Main Street
Boston, MA 02108
Tax ID: 98-7654321
Contact: Amanda Green, CEO
Phone: (617) 555-0200

PREMISES:

Address: 450 Main Street, Suite 101, Philadelphia, PA 19103
Description: Ground floor retail space in the MainStreet Plaza Building
Total Area: 2,500 square feet
Permitted Use: Coffee shop, café, and related food service operations

LEASE TERMS:

1. TERM OF LEASE
   Initial Term: Five (5) years
   Commencement Date: February 1, 2024
   Expiration Date: January 31, 2029
   
   Renewal Options: Tenant has the option to renew for two (2) additional 
   periods of five (5) years each, upon written notice given at least 180 
   days prior to expiration.

2. RENT AND PAYMENTS
   Base Rent: $8,000 per month ($96,000 per year)
   Rate per Square Foot: $3.20 per square foot per month
   
   Rent Increases: 3% annual increase on each anniversary of the Commencement Date
   
   Year 1: $8,000/month
   Year 2: $8,240/month  
   Year 3: $8,487/month
   Year 4: $8,742/month
   Year 5: $9,004/month
   
   Security Deposit: $24,000 (equivalent to three months' base rent)
   
   Payment Terms: Rent due on the first day of each month. Late payment 
   after 5 days incurs 5% late fee plus $100 administrative charge.

3. ADDITIONAL CHARGES
   Common Area Maintenance (CAM): Tenant's pro-rata share (estimated $1.50/sq ft)
   Property Taxes: Tenant responsible for proportionate share of increases
   Insurance: Tenant's pro-rata share of building insurance premiums
   Utilities: Tenant pays directly for electricity, water, gas, and internet

4. USE OF PREMISES
   Permitted Use: The Premises shall be used solely for operating a coffee 
   shop, café, and related food service business including sale of coffee, 
   tea, pastries, sandwiches, and light meals.
   
   Prohibited Uses: No use that creates excessive noise, odors, or nuisance. 
   No sale of alcohol without Landlord's written consent. No subleasing to 
   competing businesses.

5. MAINTENANCE AND REPAIRS
   
   Tenant Responsibilities:
   - Interior maintenance including walls, floors, fixtures, and equipment
   - HVAC system maintenance and filter replacement
   - Plumbing fixtures within the Premises
   - Storefront glass and doors
   - Interior painting and décor
   - Pest control within leased space
   - Daily cleaning and janitorial services
   
   Landlord Responsibilities:
   - Structural repairs to roof, foundation, and exterior walls
   - Common area maintenance and cleaning
   - Parking lot maintenance and snow removal
   - Building systems (HVAC, electrical, plumbing main lines)
   - Exterior painting and building façade
   - Landscaping and grounds maintenance

6. IMPROVEMENTS AND ALTERATIONS
   Tenant Improvements: Tenant may make leasehold improvements with Landlord's 
   prior written approval. Plans and specifications must be submitted 30 days 
   in advance.
   
   Approved Improvements: Build-out of kitchen area, installation of coffee 
   equipment, interior decorating, signage (subject to building standards).
   
   Cost: All improvement costs borne by Tenant. Tenant shall obtain all 
   necessary permits and licenses.
   
   Ownership: All improvements become property of Landlord upon installation, 
   except removable equipment and trade fixtures.

7. INSURANCE REQUIREMENTS
   
   Tenant shall maintain:
   - Commercial General Liability Insurance: $2,000,000 per occurrence
   - Property Insurance: Covering all fixtures, equipment, and inventory
   - Workers' Compensation: As required by Pennsylvania law
   - Business Interruption Insurance: Recommended
   
   Landlord named as additional insured on all policies.

8. DEFAULT AND REMEDIES
   
   Events of Default:
   - Failure to pay rent within 10 days of due date
   - Violation of any covenant or agreement in this Lease
   - Bankruptcy or insolvency of Tenant
   - Abandonment of Premises
   
   Landlord's Remedies:
   - Terminate Lease and recover possession
   - Collect all unpaid rent and damages
   - Re-let Premises and recover deficiency
   - Pursue all legal and equitable remedies

9. ASSIGNMENT AND SUBLETTING
   Tenant may not assign this Lease or sublet the Premises without Landlord's 
   prior written consent, which shall not be unreasonably withheld. Any 
   proposed assignee must meet Landlord's credit and operational standards.

10. SIGNAGE
    Tenant entitled to storefront signage subject to:
    - Compliance with local zoning ordinances
    - Building design standards
    - Landlord approval of design and placement
    - Professional installation by licensed contractor

11. HOURS OF OPERATION
    Tenant may operate business Monday-Sunday, 6:00 AM to 10:00 PM, or such 
    other hours as Tenant determines appropriate for business operations.

12. PARKING
    Tenant and employees entitled to use of 8 designated parking spaces in 
    building parking lot at no additional charge.

13. GOVERNING LAW
    This Lease shall be governed by the laws of the Commonwealth of Pennsylvania.

IN WITNESS WHEREOF, the parties have executed this Lease as of the date 
first written above.

LANDLORD:                          TENANT:
Metro Property Holdings LLC        Fresh Brew Coffee Company Inc.

By: _____________________          By: _____________________
    Robert Chen                        Amanda Green
    Property Manager                   Chief Executive Officer
    
Date: January 5, 2024             Date: January 5, 2024

Witness: _________________        Witness: _________________
    """
}


def create_pdf(text_content, output_path):
    """Create a PDF file from text content with proper formatting"""
    try:
        c = canvas.Canvas(str(output_path), pagesize=letter)
        width, height = letter
        
        # Margins
        margin_left = 1 * inch
        margin_right = 1 * inch
        margin_top = 1 * inch
        margin_bottom = 1 * inch
        
        text_width = width - margin_left - margin_right
        
        # Set up text object
        y_position = height - margin_top
        
        # Split content into lines and wrap
        lines = []
        for paragraph in text_content.split('\n'):
            if paragraph.strip():
                # Wrap long lines
                wrapped = textwrap.wrap(paragraph, width=90)
                lines.extend(wrapped)
            else:
                lines.append('')  # Empty line for spacing
        
        # Add lines to PDF with page breaks
        for line in lines:
            if y_position < margin_bottom + 20:  # Need new page
                c.showPage()
                y_position = height - margin_top
            
            c.setFont("Helvetica", 10)
            c.drawString(margin_left, y_position, line)
            y_position -= 14  # Line spacing
        
        c.save()
        return True
        
    except Exception as e:
        print(f"    Error creating PDF: {e}")
        return False


def main():
    """Main function to create all sample legal documents"""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║   LEGAL DOCUMENT GENERATOR                               ║
    ║   Creating Sample Legal PDFs                             ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    # Create Raw-Files directory
    output_dir = Path("./Raw-Files")
    output_dir.mkdir(exist_ok=True)
    print(f" Output Directory: {output_dir.absolute()}\n")
    
    # Create each document
    print(" Generating PDF documents...\n")
    success_count = 0
    
    for filename, content in LEGAL_DOCUMENTS.items():
        print(f"Creating: {filename}")
        pdf_path = output_dir / filename
        
        if create_pdf(content, pdf_path):
            print(f"Success - {pdf_path.absolute()}\n")
            success_count += 1
        else:
            print(f"Failed\n")
    
    # Summary
    print("="*60)
    print(f"Created {success_count}/{len(LEGAL_DOCUMENTS)} PDF files")
    print(f"Location: {output_dir.absolute()}")
    print("="*60)
    print("\nFiles created:")
    for pdf_file in sorted(output_dir.glob("*.pdf")):
        print(f"  • {pdf_file.name}")
    
    print("\n DONE! Ready to process with the second script.")


if __name__ == "__main__":
    main()
