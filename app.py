from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import uuid
from werkzeug.utils import secure_filename

from services.image_generator import generate_image_url, process_image_filter
from services.poem_generator import generate_poem
from services.fitness_planner import generate_fitness_plan

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'static/uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate-image', methods=['POST'])
def api_generate_image():
    data = request.json
    prompt = data.get('prompt', '')
    style = data.get('style', 'none')
    
    if not prompt:
        return jsonify({"error": "Prompt is required"}), 400
        
    image_url = generate_image_url(prompt, style)
    return jsonify({"success": True, "image_url": image_url})

@app.route('/api/transform-image', methods=['POST'])
def api_transform_image():
    if 'image' not in request.files:
        return jsonify({"error": "No image provided"}), 400
        
    file = request.files['image']
    style = request.form.get('style', 'greyscale')
    
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
        
    if file:
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4().hex}_{filename}"
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(input_path)
        
        output_filename = f"styled_{unique_filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        try:
            process_image_filter(input_path, output_path, style)
            return jsonify({"success": True, "image_url": f"/static/uploads/{output_filename}"})
        except Exception as e:
            return jsonify({"error": str(e)}), 500

@app.route('/api/generate-poem', methods=['POST'])
def api_generate_poem():
    data = request.json
    emotion = data.get('emotion', 'happy')
    form = data.get('form', 'free verse')
    topic = data.get('topic', 'life')
    
    poem_content = generate_poem(emotion, form, topic)
    return jsonify({"success": True, "poem": poem_content})

@app.route('/api/generate-workout', methods=['POST'])
def api_generate_workout():
    data = request.json
    try:
        height = float(data.get('height', 0))
        weight = float(data.get('weight', 0))
        age = int(data.get('age', 0))
        gender = data.get('gender', 'male')
        activity = data.get('activity', 'sedentary')
        goal = data.get('goal', 'maintenance')
        
        plan = generate_fitness_plan(height, weight, age, gender, activity, goal)
        return jsonify({"success": True, "plan": plan})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
