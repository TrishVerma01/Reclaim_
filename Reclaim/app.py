import streamlit as st # type: ignore
import pytesseract # type: ignore
from PIL import Image # type: ignore
import re

from analyzer import analyze_chat
from extractor import extract_evidence
from report_generator import generate_pdf

# Tesseract Path
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\Trish\Desktop\OCR\tesseract.exe"

st.set_page_config(page_title="RECLAIM", page_icon="🛡️")

st.title(" RECLAIM - Digital Blackmail Response System")

st.write("Upload chats or screenshots to detect threats and generate a cybercrime report.")

# USER INPUT
attacker = st.text_input("Attacker Username / ID")
platform = st.text_input("Platform (Instagram / WhatsApp / Telegram etc)")

chat_input = st.text_area("Paste conversation here")

# SCREENSHOT UPLOAD
uploaded_images = st.file_uploader(
    "Upload chat screenshots",
    type=["png","jpg","jpeg"],
    accept_multiple_files=True
)

ocr_text = ""

# OCR PROCESSING
if uploaded_images:

    st.subheader("OCR Processing Screenshots")

    for img in uploaded_images:

        image = Image.open(img)
        text = pytesseract.image_to_string(image)

        ocr_text += text + "\n"

    st.text_area("Extracted Text From Screenshots", ocr_text)

    chat_input += "\n" + ocr_text


# ANALYSIS BUTTON
if st.button("Analyze Case"):

    if chat_input.strip() == "":
        st.warning("Please paste chat or upload screenshots first.")
        st.stop()

    level, score, threats = analyze_chat(chat_input)

    evidence = extract_evidence(chat_input)

    # THREAT LEVEL
    st.subheader("Threat Level")

    if level == "HIGH":
        st.error(level)

    elif level == "MEDIUM":
        st.warning(level)

    else:
        st.success(level)

    # THREAT HIGHLIGHT FEATURE
    st.subheader("Detected Threat Messages")

    if threats:

        for t in threats:
            st.markdown(
                f"<div style='color:red;font-weight:bold'>⚠ {t}</div>",
                unsafe_allow_html=True
            )

    else:
        st.write("No direct threats detected.")

    # EVIDENCE
    st.subheader("Extracted Evidence")

    st.write(evidence)

    # CYBERCRIME COMPLAINT GENERATOR
    st.subheader("Cybercrime Complaint Draft")

    threat_text = "\n".join(threats)

    complaint = f"""
To,
The Cyber Crime Cell

Subject: Complaint regarding online blackmail / sextortion

Respected Sir/Madam,

I would like to report an incident of digital blackmail that occurred on {platform}.

The individual identified as '{attacker}' threatened me through online messages.

The threatening content detected includes:

{threat_text}

This incident has caused distress and fear. I request the Cyber Crime Cell to kindly investigate the matter and take appropriate legal action.

The extracted evidence and chat screenshots are attached with this report.

Sincerely,
Victim
"""

    st.text_area("Generated Complaint", complaint, height=250)

    st.download_button(
        "Download Complaint Draft",
        complaint,
        "cybercrime_complaint.txt"
    )

    # GENERATE PDF REPORT
    pdf = generate_pdf(level, threats, evidence, attacker, platform, uploaded_images)

    with open(pdf, "rb") as f:

        st.download_button(
            "Download Evidence Report",
            f,
            "evidence_report.pdf"
        )