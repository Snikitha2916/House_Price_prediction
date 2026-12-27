
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO


def generate_report(property_data):
    buffer = BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=A4)
    pdf.setTitle("HomePrice Prediction Report")

    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(50, 790, "HomePrice")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 765, "House Price Prediction Report")
    pdf.line(50, 750, 540, 750)

    y = 710

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Property Details")
    y -= 35

    pdf.setFont("Helvetica", 12)

    details = [
        ("Area", f"{property_data['Area']} sq.ft"),
        ("Bedrooms", str(property_data["Bedrooms"])),
        ("Bathrooms", str(property_data["Bathrooms"])),
        ("Property Age", f"{property_data['Age']} years"),
        ("Parking", str(property_data["Parking"]))
    ]

    for label, value in details:
        pdf.drawString(60, y, f"{label}: {value}")
        y -= 25

    y -= 20

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(
        50, y,
        f"Estimated Price: Rs. {property_data['Price']:.2f} Lakhs"
    )

    y -= 45

    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        50, y,
        "This estimate is generated using an experimental ML model."
    )

    y -= 18

    pdf.drawString(
        50, y,
        "It is based on simulated training data and is not a market valuation."
    )

    pdf.save()
    buffer.seek(0)

    return buffer.getvalue()
