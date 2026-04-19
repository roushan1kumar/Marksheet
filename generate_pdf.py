import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os

df = pd.read_csv("dataset/marksheet.csv")

os.makedirs("output_pdfs", exist_ok=True)

def create_pdf(row):
    file_name = f"output_pdfs/{row['Roll_No']}.pdf"
    doc = SimpleDocTemplate(file_name)

    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph(f"MARKSHEET", styles["Title"]))
    content.append(Spacer(1, 12))

    content.append(Paragraph(f"Name: {row['Name']}", styles["Normal"]))
    content.append(Paragraph(f"Roll No: {row['Roll_No']}", styles["Normal"]))
    content.append(Paragraph(f"Class: {row['Class']}", styles["Normal"]))
    content.append(Spacer(1, 12))

    content.append(Paragraph(f"English: {row['English']}", styles["Normal"]))
    content.append(Paragraph(f"Math: {row['Math']}", styles["Normal"]))
    content.append(Paragraph(f"Science: {row['Science']}", styles["Normal"]))
    content.append(Paragraph(f"Social Science: {row['Social_Science']}", styles["Normal"]))
    content.append(Paragraph(f"Hindi: {row['Hindi']}", styles["Normal"]))

    content.append(Spacer(1, 12))
    content.append(Paragraph(f"Total: {row['Total']}", styles["Normal"]))
    content.append(Paragraph(f"Percentage: {row['Percentage']}", styles["Normal"]))
    content.append(Paragraph(f"Result: {row['Result']}", styles["Normal"]))

    doc.build(content)

for _, row in df.iterrows():
    create_pdf(row)

print("PDFs generated!")