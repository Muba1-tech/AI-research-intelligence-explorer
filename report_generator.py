from fpdf import FPDF

def generate_pdf(papers):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=10)

    # --- Title Page ---
    pdf.add_page()
    pdf.set_font("Arial", "B", 24)
    pdf.ln(80)  # Vertical spacing to center the title
    pdf.cell(0, 10, "AI Research Intelligence Report", 0, 1, "C")
    pdf.ln(10)
    pdf.set_font("Arial", "I", 14)
    pdf.cell(0, 10, f"Total Papers Included: {len(papers)}", 0, 1, "C")

    for p in papers:
        pdf.add_page()
        
        # --- Header ---
        pdf.set_font("Arial", "I", 8)
        pdf.set_text_color(150, 150, 150)  # Gray text
        pdf.cell(0, 10, "AI Research Intelligence Explorer", 0, 1, "R")
        pdf.ln(5)
        pdf.set_text_color(0, 0, 0)  # Reset text color to black

        pdf.set_font("Arial", "B", 12)
        pdf.multi_cell(0, 8, p["title"])

        pdf.set_font("Arial", "I", 10)
        pdf.multi_cell(0, 6, f"Published: {p['published'][:10]} | Authors: {', '.join(p['authors'])}")
        pdf.ln(2)

        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 6, p["summary"][:500])

    path = "report.pdf"
    pdf.output(path)
    return path