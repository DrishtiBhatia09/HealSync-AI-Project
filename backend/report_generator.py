from fpdf import FPDF

def generate_report(disease, score, result):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font(
        "Arial",
        "B",
        16
    )

    pdf.cell(
        200,
        10,
        "HealSync AI Medical Report",
        ln=True,
        align="C"
    )

    pdf.ln(10)

    pdf.set_font(
        "Arial",
        size=12
    )

    pdf.cell(
        200,
        10,
        f"Disease: {disease}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        f"Risk Score: {score}%",
        ln=True
    )

    pdf.cell(
        200,
        10,
        f"Result: {result}",
        ln=True
    )

    pdf.output("health_report.pdf")