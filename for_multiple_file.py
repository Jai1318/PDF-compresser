from pdf2image import convert_from_path
from fpdf import FPDF
import os

# ===== CONFIG =====
input_folder = r"C:\Users\jayan\Downloads\to_compress"
output_folder = r"C:\Users\jayan\Downloads\compressed_files"
poppler_path = r"C:\poppler\poppler-24.08.0\Library\bin"
dpi = 70
quality = 20
# ===================

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(".pdf"):
        input_pdf = os.path.join(input_folder, filename)
        output_pdf = os.path.join(output_folder, f"compressed_{filename}")

        try:
            images = convert_from_path(input_pdf, dpi=dpi, poppler_path=poppler_path)

            pdf = FPDF()
            for i, img in enumerate(images):
                temp_img = f"temp_{i}.jpg"
                img.save(temp_img, "JPEG", quality=quality)
                pdf.add_page()
                pdf.image(temp_img, x=0, y=0, w=210, h=297)
                os.remove(temp_img)

            pdf.output(output_pdf)

            size_kb = os.path.getsize(output_pdf) / 1024
            print(f"{filename} → {output_pdf} | Size: {size_kb:.2f} KB")

        except Exception as e:
            print(f"Failed to process {filename}: {e}")
