from flask import Flask, render_template, request, jsonify, send_file
import os
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from utils.summarizer import summarize_text

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'txt'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Render the main upload page"""
    return render_template('index.html')

@app.route('/result')
def result():
    """Render the results page"""
    return render_template('result.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and summarization"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Read the uploaded file
            with open(filepath, 'r', encoding='utf-8') as f:
                original_text = f.read()
            
            # Summarize the text
            summarized_text = summarize_text(original_text)
            
            # Save summarized text to a file
            summary_filename = f"summary_{filename}"
            summary_filepath = os.path.join(app.config['UPLOAD_FOLDER'], summary_filename)
            with open(summary_filepath, 'w', encoding='utf-8') as f:
                f.write(summarized_text)
            
            return jsonify({
                'success': True,
                'original_text': original_text,
                'summarized_text': summarized_text,
                'summary_filename': summary_filename
            })
        except Exception as e:
            return jsonify({'error': f'Error processing file: {str(e)}'}), 500
    else:
        return jsonify({'error': 'Invalid file type. Please upload a .txt file'}), 400

@app.route('/download/<filename>')
def download_file(filename):
    """Download the summarized text file"""
    try:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(filename))
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True, download_name=filename)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Error downloading file: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

