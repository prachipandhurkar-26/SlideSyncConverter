from flask import Flask, request, send_file, jsonify
import os
from pptx import Presentation
import pdfkit

app = Flask(_name_)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if not file.filename.endswith('.pptx'):
        return jsonify({'error': 'File type not supported. Please upload a .pptx file.'}), 400
    
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # Convert PPTX to PDF
    pdf_path = convert_pptx_to_pdf(filepath)

    if pdf_path:
        return send_file(pdf_path, as_attachment=True)
    else:
        return jsonify({'error': 'Conversion failed'}), 500

def convert_pptx_to_pdf(pptx_path):
    pdf_path = pptx_path.replace('.pptx', '.pdf')
    # Here you could integrate pdfkit or LibreOffice command line
    presentation = Presentation(pptx_path)

    # Create a temporary HTML file to convert to PDF
    html_content = "<html><body>"
    
    for slide in presentation.slides:
        html_content += "<div style='page-break-after: always;'>"
        for shape in slide.shapes:
            if shape.has_text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    html_content += f"<p>{paragraph.text}</p>"
        html_content += "</div>"
    
    html_content += "</body></html>"

    with open('temp.html', 'w') as f:
        f.write(html_content)

    pdfkit.from_file('temp.html', pdf_path)
    os.remove('temp.html')
    
    return pdf_path

if _name_ == '_main_':
    app.run(debug=True)