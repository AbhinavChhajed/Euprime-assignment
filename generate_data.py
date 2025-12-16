import pandas as pd
import random

# A more professional, diverse list of 25 candidates to test your ranking logic.
data = [
    # --- TIER 1: THE "WHALES" (High Probability to Buy) ---
    # These should score 80-100 points
    {
        "Name": "Dr. Elena Rostova",
        "Title": "Director of Toxicology",
        "Company": "Helix Therapeutics",
        "Location": "Boston, MA",
        "HQ_Location": "Boston, MA",
        "Funding_Status": "Series B",
        "Paper_Title": "Validation of 3D Hepatic Spheroids for DILI Prediction",
        "Email": "e.rostova@helixthera.com",
        "LinkedIn": "linkedin.com/in/erostova-tox"
    },
    {
        "Name": "Marcus Thorne",
        "Title": "VP of Preclinical Safety",
        "Company": "Novus Bio",
        "Location": "San Francisco, CA",
        "HQ_Location": "San Francisco, CA",
        "Funding_Status": "Series A",
        "Paper_Title": "Organ-on-Chip Models in Safety Pharmacology",
        "Email": "m.thorne@novusbio.io",
        "LinkedIn": "linkedin.com/in/mthorne-safety"
    },
    {
        "Name": "Dr. Sarah Al-Fayed",
        "Title": "Head of Safety Assessment",
        "Company": "AstraZeneca",
        "Location": "Cambridge, UK",
        "HQ_Location": "Cambridge, UK",
        "Funding_Status": "Public",
        "Paper_Title": "Investigative Toxicology: New Approaches to Hepatotoxicity",
        "Email": "sarah.alfayed@astrazeneca.com",
        "LinkedIn": "linkedin.com/in/salfayed"
    },
    {
        "Name": "Hiroshi Tanaka",
        "Title": "Director, In Vitro Pharmacology",
        "Company": "Takeda",
        "Location": "Boston, MA",
        "HQ_Location": "Tokyo, Japan", # HQ is different (International)
        "Funding_Status": "Public",
        "Paper_Title": "High-throughput screening using 3D micro-tissues",
        "Email": "hiroshi.tanaka@takeda.com",
        "LinkedIn": "linkedin.com/in/htanaka"
    },

    # --- TIER 2: STRONG PROSPECTS (Good Title or Funding, missing one piece) ---
    # These should score 50-79 points
    {
        "Name": "Jennifer Wu",
        "Title": "Senior Scientist, Toxicology",
        "Company": "Genentech",
        "Location": "South San Francisco, CA",
        "HQ_Location": "South San Francisco, CA",
        "Funding_Status": "Public",
        "Paper_Title": "", # No paper, but great title/company
        "Email": "wu.jennifer@gene.com",
        "LinkedIn": "linkedin.com/in/jenniferwu-sci"
    },
    {
        "Name": "David Muller",
        "Title": "Lead Toxicologist",
        "Company": "BioStart DACH",
        "Location": "Basel, Switzerland", # European Hub
        "HQ_Location": "Basel, Switzerland",
        "Funding_Status": "Series A",
        "Paper_Title": "Liver Toxicity Markers in Early Discovery",
        "Email": "d.muller@biostart.ch",
        "LinkedIn": "linkedin.com/in/dmuller"
    },
    {
        "Name": "Amara Okafor",
        "Title": "Principal Investigator",
        "Company": "Broad Institute",
        "Location": "Cambridge, MA",
        "HQ_Location": "Cambridge, MA",
        "Funding_Status": "Grant Funded",
        "Paper_Title": "Genomic markers in hepatic failure",
        "Email": "aokafor@broad.org",
        "LinkedIn": "linkedin.com/in/aokafor"
    },
    {
        "Name": "Linda Wei",
        "Title": "Director of R&D",
        "Company": "Frontier Bio",
        "Location": "Remote (Colorado)", # Remote Worker Test
        "HQ_Location": "Boston, MA", 
        "Funding_Status": "Series B",
        "Paper_Title": "",
        "Email": "lwei@frontierbio.com",
        "LinkedIn": "linkedin.com/in/lwei-rnd"
    },

    # --- TIER 3: ACADEMIC / LOW BUDGET (Good Science, Low Buying Power) ---
    # These should score 30-50 points
    {
        "Name": "Dr. Aris Thorne",
        "Title": "Postdoctoral Fellow",
        "Company": "University of Texas",
        "Location": "Austin, TX",
        "HQ_Location": "Austin, TX",
        "Funding_Status": "Grant Funded",
        "Paper_Title": "3D Liver Models for Academic Research",
        "Email": "aris.thorne@utexas.edu",
        "LinkedIn": "linkedin.com/in/athorne-phd"
    },
    {
        "Name": "Priya Singh",
        "Title": "PhD Candidate",
        "Company": "Imperial College London",
        "Location": "London, UK",
        "HQ_Location": "London, UK",
        "Funding_Status": "Grant Funded",
        "Paper_Title": "Mechanisms of Drug Toxicity",
        "Email": "p.singh@imperial.ac.uk",
        "LinkedIn": "linkedin.com/in/psingh-student"
    },
    {
        "Name": "Felipe Garcia",
        "Title": "Lab Manager",
        "Company": "Univ. of Barcelona",
        "Location": "Barcelona, Spain",
        "HQ_Location": "Barcelona, Spain",
        "Funding_Status": "Grant Funded",
        "Paper_Title": "",
        "Email": "fgarcia@ub.edu",
        "LinkedIn": "linkedin.com/in/fgarcia-lab"
    },

    # --- TIER 4: THE "NOISE" (Irrelevant or Low Priority) ---
    # These should score < 20 points
    {
        "Name": "John Smith",
        "Title": "HR Manager", # Wrong Role
        "Company": "Pfizer",
        "Location": "New York, NY",
        "HQ_Location": "New York, NY",
        "Funding_Status": "Public",
        "Paper_Title": "",
        "Email": "jsmith.hr@pfizer.com",
        "LinkedIn": "linkedin.com/in/jsmith-hr"
    },
    {
        "Name": "Amanda Jones",
        "Title": "Sales Representative", # Wrong Role
        "Company": "Thermo Fisher",
        "Location": "Chicago, IL",
        "HQ_Location": "Waltham, MA",
        "Funding_Status": "Public",
        "Paper_Title": "",
        "Email": "amanda.jones@thermofisher.com",
        "LinkedIn": "linkedin.com/in/ajones-sales"
    },
    {
        "Name": "Robert Brown",
        "Title": "Software Engineer", # Wrong Role
        "Company": "Ginkgo Bioworks",
        "Location": "Remote (Oregon)",
        "HQ_Location": "Boston, MA",
        "Funding_Status": "Public",
        "Paper_Title": "",
        "Email": "rbrown@ginkgo.com",
        "LinkedIn": "linkedin.com/in/rbrown-dev"
    },
    {
        "Name": "Emily Clark",
        "Title": "Marketing Associate", # Wrong Role
        "Company": "Moderna",
        "Location": "Cambridge, MA",
        "HQ_Location": "Cambridge, MA",
        "Funding_Status": "Public",
        "Paper_Title": "",
        "Email": "eclark@moderna.com",
        "LinkedIn": "linkedin.com/in/eclark-mkt"
    },
    {
        "Name": "Michael Scott",
        "Title": "Regional Manager",
        "Company": "Paper Supply Co",
        "Location": "Scranton, PA",
        "HQ_Location": "Scranton, PA",
        "Funding_Status": "Private",
        "Paper_Title": "",
        "Email": "mscott@dundermifflin.com",
        "LinkedIn": "linkedin.com/in/mscott"
    },
    {
        "Name": "Chen Wei",
        "Title": "Data Analyst",
        "Company": "FinTech Corp",
        "Location": "Singapore",
        "HQ_Location": "Singapore",
        "Funding_Status": "Series C",
        "Paper_Title": "Machine Learning in Finance", # Irrelevant Paper
        "Email": "cwei@fintech.sg",
        "LinkedIn": "linkedin.com/in/cwei-data"
    },
    {
        "Name": "Hans Gruber",
        "Title": "Project Manager",
        "Company": "Nakatomi Trading",
        "Location": "Los Angeles, CA",
        "HQ_Location": "Tokyo, Japan",
        "Funding_Status": "Private",
        "Paper_Title": "",
        "Email": "hgruber@nakatomi.com",
        "LinkedIn": "linkedin.com/in/hgruber"
    },
    {
        "Name": "Sarah Connor",
        "Title": "Operations Lead",
        "Company": "Cyberdyne Systems",
        "Location": "Remote (Nevada)",
        "HQ_Location": "Sunnyvale, CA",
        "Funding_Status": "Public",
        "Paper_Title": "",
        "Email": "sconnor@cyberdyne.com",
        "LinkedIn": "linkedin.com/in/sconnor"
    },
    {
        "Name": "Dr. Otto Octavius",
        "Title": "Lead Physicist", # Wrong Science
        "Company": "Fusion Projects",
        "Location": "New York, NY",
        "HQ_Location": "New York, NY",
        "Funding_Status": "Grant Funded",
        "Paper_Title": "Sustainable Energy Fusion",
        "Email": "otto@fusion.org",
        "LinkedIn": "linkedin.com/in/ooctavius"
    },
    {
        "Name": "Eleanor Shellstrop",
        "Title": "Sales Assistant",
        "Company": "Fake Meds Inc",
        "Location": "Phoenix, AZ",
        "HQ_Location": "Phoenix, AZ",
        "Funding_Status": "Unknown",
        "Paper_Title": "",
        "Email": "eleanor@fakemeds.com",
        "LinkedIn": "linkedin.com/in/eshellstrop"
    },
    {
        "Name": "Chidi Anagonye",
        "Title": "Professor of Ethics",
        "Company": "St. John's University",
        "Location": "New York, NY",
        "HQ_Location": "New York, NY",
        "Funding_Status": "Grant Funded",
        "Paper_Title": "Moral Philosophy in Medicine", # Irrelevant Paper
        "Email": "chidi@stjohns.edu",
        "LinkedIn": "linkedin.com/in/canagonye"
    },
    {
        "Name": "Tahani Al-Jamil",
        "Title": "Philanthropist",
        "Company": "Al-Jamil Foundation",
        "Location": "London, UK",
        "HQ_Location": "London, UK",
        "Funding_Status": "Private",
        "Paper_Title": "",
        "Email": "tahani@aljamil.org",
        "LinkedIn": "linkedin.com/in/taljamil"
    },
    {
        "Name": "Jason Mendoza",
        "Title": "Dancer", # Completely wrong
        "Company": "Dance Crew",
        "Location": "Jacksonville, FL",
        "HQ_Location": "Jacksonville, FL",
        "Funding_Status": "None",
        "Paper_Title": "",
        "Email": "jason@dance.com",
        "LinkedIn": "linkedin.com/in/jmendoza"
    },
    {
        "Name": "Janet Valid",
        "Title": "AI Assistant",
        "Company": "The Void",
        "Location": "Remote",
        "HQ_Location": "The Void",
        "Funding_Status": "Unlimited",
        "Paper_Title": "",
        "Email": "janet@void.com",
        "LinkedIn": "linkedin.com/in/janet"
    }
]

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("candidates.csv", index=False)
print("candidates.csv created successfully with 25 diverse rows!")