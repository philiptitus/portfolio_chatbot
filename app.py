from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot_service import ChatbotService
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize chatbot service
chatbot_service = ChatbotService()

@app.route('/api/chatbot/', methods=['POST'])
def chatbot_api():
    """Chatbot API endpoint matching Django URL pattern."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON format'}), 400
        
        question = data.get('question', '').strip()
        if not question:
            return jsonify({'error': 'Question is required'}), 400
        
        result = chatbot_service.process_question(question)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint for Lambda."""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)