from fpdf import FPDF # type: ignore

class EvidencePDF(FPDF):
    pass

def safe_text(text):
    return str(text).encode("latin-1", "ignore").decode("latin-1")

def generate_pdf(level, threats, evidence, attacker, platform, screenshots):

    pdf = EvidencePDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200,10,safe_text("Digital Blackmail Evidence Report"),ln=True)

    pdf.cell(200,10,safe_text("Threat Level: "+level),ln=True)
    pdf.cell(200,10,safe_text("Attacker Username: "+attacker),ln=True)
    pdf.cell(200,10,safe_text("Platform: "+platform),ln=True)

    pdf.ln(5)
    pdf.cell(200,10,"Detected Threat Messages:",ln=True)

    for t in threats:
        pdf.multi_cell(0,8,safe_text(t))

    pdf.ln(5)
    pdf.cell(200,10,"Extracted Evidence:",ln=True)

    for key,val in evidence.items():
        pdf.multi_cell(0,8,safe_text(f"{key}: {val}"))

    if screenshots:
        pdf.add_page()
        pdf.cell(200,10,"Attached Screenshot Evidence",ln=True)

        for img in screenshots:
            img_path = f"temp_{img.name}"
            with open(img_path,"wb") as f:
                f.write(img.getbuffer())

            pdf.image(img_path,w=170)

    file_path="evidence_report.pdf"
    pdf.output(file_path)

    return file_path