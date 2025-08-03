from pdf2image import convert_from_path
from fpdf import FPDF
import os

# ====== CONFIGURATION ======
input_pdf = r"C:\Users\jayan\Downloads\Compressed_Adobe_Scan (1).pdf"
output_pdf = r"C:\Users\jayan\Downloads\Compressed_Adobe_Scan_500KB.pdf"
poppler_path = r"C:\poppler\poppler-24.08.0\Library\bin"
# ===========================

images = convert_from_path(input_pdf, dpi=95, poppler_path=poppler_path)

pdf = FPDF()
for i, img in enumerate(images):
    temp_img = f"temp_page_{i}.jpg"
    img.save(temp_img, "JPEG", quality=20)
    pdf.add_page()
    pdf.image(temp_img, x=0, y=0, w=210, h=297)
    os.remove(temp_img)

pdf.output(output_pdf)

final_size_kb = os.path.getsize(output_pdf) / 1024
print(f"Compressed file saved as: {output_pdf}")
print(f"Final size: {final_size_kb:.2f} KB")
