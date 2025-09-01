from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from dotenv import load_dotenv

# Load environment variables FIRST
load_dotenv()

# Now import the gemini helper
from gemini_helper import generate_dating_message

app = Flask(__name__)
CORS(app)

@app.route('/')
def serve_frontend():
    return send_from_directory('../frontend', 'index.html')

@app.route('/<path:path>')
def serve_static_files(path):
    return send_from_directory('../frontend', path)

@app.route('/api/generate-message', methods=['POST'])
def generate_message():
    try:
        data = request.json
        user_profile = data.get('userProfile', '')
        match_profile = data.get('matchProfile', '')
        conversation_context = data.get('conversationContext', '')
        tone = data.get('tone', 'friendly')
        
        # Check if API key is available
        if not os.getenv('GEMINI_API_KEY'):
            return jsonify({'message': "Hey! I'd love to help you craft a message. (Note: API key not configured)"})
            
        message = generate_dating_message(
            user_profile, 
            match_profile, 
            conversation_context, 
            tone
        )
        
        return jsonify({'message': message})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Check if API key is available
    if not os.getenv('GEMINI_API_KEY'):
        print("WARNING: GEMINI_API_KEY not found in environment variables")
        print("The app will use fallback responses instead of the Gemini API")
    else:
        print("GEMINI_API_KEY found, starting server...")
        
    app.run(debug=True, port=5000)