# Fichier app.py généré
import os
from flask import Flask, render_template, request, send_file, after_this_request
from convertisseur import convert # On importe la fonction de Claude
from pathlib import Path

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Créer le dossier uploads s'il n'existe pas
Path(UPLOAD_FOLDER).mkdir(exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "Aucun fichier envoyé", 400
    
    file = request.files['file']
    if file.filename == '':
        return "Aucun fichier sélectionné", 400

    if file and file.filename.endswith('.pdf'):
        pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(pdf_path)
        
        # Conversion
        try:
            docx_path = convert(pdf_path)
            
            # Nettoyage après l'envoi : supprimer les fichiers pour ne pas encombrer le serveur
            @after_this_request
            def remove_file(response):
                try:
                    os.remove(pdf_path)
                    os.remove(docx_path)
                except Exception as e:
                    print(f"Erreur lors de la suppression : {e}")
                return response

            return send_file(docx_path, as_attachment=True)
        except Exception as e:
            return f"Erreur lors de la conversion : {str(e)}", 500

if __name__ == '__main__':
    app.run(debug=True, host ='0.0.0.0', port=5000)