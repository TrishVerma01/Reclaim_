# Reclaim  
### Privacy-First Digital Response System for Sextortion & Digital Blackmail

Reclaim is a prototype system designed to help victims of **digital blackmail and sextortion** take the first safe step toward reporting cybercrime. The platform analyzes threatening conversations, extracts key evidence, and generates structured documentation that can assist during cybercrime reporting.

This project was presented at **Smart Solutions Exhibition 2.0 (EKATVA’26)** hosted by **Shri Mata Vaishno Devi University (SMVDU)**, where it secured **1st place in the Deliver a Talk – Idea Presentation category.**
<img width="1920" height="1020" alt="Screenshot 2026-03-10 173000" src="https://github.com/user-attachments/assets/7b99bf40-64dd-41fa-915a-3dfbd05f893b" />
---

# Problem

Digital blackmail and sextortion cases are increasing rapidly. In many situations:

- Victims panic and delete conversations  
- Critical evidence is lost before reporting  
- Victims are unsure how to proceed  
- Fear of identity exposure prevents victims from seeking help  

While cybercrime portals allow complaint submission, they do not assist victims in **preserving evidence and preparing documentation before reporting**.

---

# Solution

Reclaim acts as a **digital first-response assistant**.

The system helps users:

- Analyze threatening conversations
- Detect sextortion or coercive patterns
- Extract critical identifiers (UPI IDs, phone numbers, crypto wallets)
- Preserve digital evidence
- Generate structured evidence reports
- Assist victims in preparing documentation for cybercrime reporting

All analysis is designed to run **locally**, ensuring privacy and security.

---

# Features

- Chat threat detection  
- Sextortion and coercion pattern detection  
- Screenshot text extraction using OCR  
- Evidence extraction from conversations  
- UPI ID detection  
- Phone number detection  
- Crypto wallet detection  
- Money demand identification  
- Automated PDF evidence report generation  
- Screenshot attachment in reports  
- Privacy-first architecture (local processing)

---

# Tech Stack

**Language**
- Python

**Frontend Interface**
- Streamlit

**OCR**
- Tesseract OCR  
- Pillow

**Threat Detection**
- Custom rule-based NLP logic

**Evidence Extraction**
- Regex pattern recognition

**Report Generation**
- FPDF

**Architecture**
- Local processing (no external storage)

---

# Project Structure
Reclaim/
│
├── app.py # Main Streamlit application
├── analyzer.py # Threat detection engine
├── extractor.py # Evidence extraction module
├── report_generator.py # Evidence report generation
├── requirements.txt # Project dependencies
└── README.md


---

# Installation

## 1. Clone the repository
git clone https://github.com/TrishVerma01/Reclaim_.git

cd Reclaim_


---

## 2. Install dependencies

---
pip install -r requirements.txt

or
pip install streamlit pytesseract pillow fpdf


---

## 3. Install Tesseract OCR

Download Tesseract:

https://github.com/UB-Mannheim/tesseract/wiki

After installing, ensure the executable path is accessible.

Example for Windows:

---
C:\Program Files\Tesseract-OCR\tesseract.exe

---

# Running the Application

Start the Streamlit app:
streamlit run app.py

The application will open in your browser:
http://localhost:8501

---

# How to Use

### Step 1 — Enter Attacker Information
Provide the attacker’s username and the platform (Instagram, WhatsApp, Telegram, etc.).

### Step 2 — Provide Conversation Evidence
You can either:

- Paste the chat text  
or  
- Upload screenshots of the conversation  

Multiple screenshots can be uploaded.


---

### Step 3 — OCR Processing
If screenshots are uploaded, the system extracts conversation text using OCR.

---

### Step 4 — Threat Analysis
The system analyzes the text for:

- Sextortion threats
- Sexual coercion
- Payment demands
- Threats of exposure
<img width="1920" height="1020" alt="Screenshot 2026-03-02 152606" src="https://github.com/user-attachments/assets/50b10d71-b65a-41b8-9c07-053b61f32bf6" />


---

### Step 5 — Evidence Extraction
Reclaim automatically identifies digital identifiers such as:

- UPI IDs
- Phone numbers
- Crypto wallets
- URLs
- Demanded amounts
<img width="1920" height="1020" alt="Screenshot 2026-03-02 152616" src="https://github.com/user-attachments/assets/114e0154-b925-46ed-b5e1-1a08a1e4a65a" />

---

### Step 6 — Generate Evidence Report
A structured **PDF evidence report** is generated containing:

- Threat messages
- Extracted identifiers
- Threat severity level
- Attached screenshots

This report can assist victims when filing cybercrime complaints.
<img width="1920" height="1020" alt="Screenshot 2026-03-02 152629" src="https://github.com/user-attachments/assets/2a764555-a45b-483f-b4c1-0d4102de9f68" />

---

# Privacy

Reclaim is designed with a **privacy-first architecture**.

- No chats are uploaded
- No user data is stored
- All processing runs locally on the device

---

# Future Improvements

- Machine learning-based threat detection
- Browser extension for real-time protection
- Integration with cybercrime reporting portals
- Improved OCR accuracy
- Evidence timeline generation  

---

# License
This project is created for **educational and research purposes**.


