from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from datetime import datetime
import random

app = Flask(__name__)
CORS(app)

app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'bmp'}
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

CLASSES = {
    0: {'name': 'Naevus mélanocytaire', 'type': 'Bénin', 'risk': 'Faible', 
        'description': 'Grain de beauté bénin, surveillance normale recommandée'},
    1: {'name': 'Mélanome', 'type': 'Malin', 'risk': 'Élevé', 
        'description': 'Forme agressive de cancer de la peau, consultation urgente nécessaire'},
    2: {'name': 'Kératose bénigne', 'type': 'Bénin', 'risk': 'Faible',
        'description': 'Lésion bénigne liée à l\'âge, surveillance normale'},
    3: {'name': 'Carcinome basocellulaire', 'type': 'Malin', 'risk': 'Modéré',
        'description': 'Cancer cutané à croissance lente, traitement nécessaire'},
    4: {'name': 'Kératose actinique', 'type': 'Pré-cancéreux', 'risk': 'Modéré',
        'description': 'Lésion précancéreuse due au soleil, surveillance rapprochée'},
    5: {'name': 'Lésion vasculaire', 'type': 'Bénin', 'risk': 'Faible',
        'description': 'Lésion des vaisseaux sanguins, bénigne'},
    6: {'name': 'Dermatofibrome', 'type': 'Bénin', 'risk': 'Faible',
        'description': 'Lésion cutanée bénigne, sans danger'}
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'message': 'API fonctionne!'})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'Aucune image fournie'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'Nom de fichier vide'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Format non supporté'}), 400
        
        filename = secure_filename(f"{datetime.now().timestamp()}_{file.filename}")
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Nettoyage
        if os.path.exists(filepath):
            os.remove(filepath)
        
        # Simulation de prédiction
        predicted_class = random.randint(0, 6)
        confidence = random.randint(65, 98)
        
        result = {
            'prediction': {
                'class_id': predicted_class,
                'class_name': CLASSES[predicted_class]['name'],
                'type': CLASSES[predicted_class]['type'],
                'risk_level': CLASSES[predicted_class]['risk'],
                'description': CLASSES[predicted_class]['description'],
                'confidence': confidence,
                'color': '#4CAF50'
            },
            'all_probabilities': [
                {'class_name': CLASSES[i]['name'], 'probability': random.randint(0, 100)}
                for i in range(len(CLASSES))
            ],
            'recommendations': [
                {'priority': 'Normal', 'action': 'Surveillance régulière de la lésion', 'icon': '👁️'},
                {'priority': 'Prévention', 'action': 'Auto-examen mensuel de la peau', 'icon': '🔍'}
            ],
            'image_quality': {'message': 'Qualité d\'image bonne', 'overall': 75}
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)