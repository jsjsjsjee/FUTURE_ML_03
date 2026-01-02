from flask import Flask, render_template, request, jsonify
import os
from utils import MedicalChatbot

app = Flask(__name__)

# Initialize chatbot with your OpenRouter API key
OPENROUTER_API_KEY = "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"  # Replace with your key
PDF_PATH = "training.pdf"

# Initialize the chatbot
chatbot = MedicalChatbot(PDF_PATH, OPENROUTER_API_KEY)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Please enter a message'}), 400
        
        # Get chat history if available
        chat_history = data.get('history', [])
        
        # Get response from chatbot
        response = chatbot.chat(user_message, chat_history)
        
        # Update chat history
        updated_history = chat_history + [
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": response}
        ]
        
        return jsonify({
            'response': response,
            'history': updated_history
        })
        
    except Exception as e:
        print(f"Server error: {str(e)}")
        return jsonify({'error': 'Server error occurred. Please try again.'}), 500

@app.route('/clear', methods=['POST'])
def clear_chat():
    return jsonify({'status': 'Chat cleared', 'history': []})

if __name__ == '__main__':
    print("Medical AI Chatbot starting...")
    print(f"PDF loaded: {os.path.exists(PDF_PATH)}")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, port=5000)