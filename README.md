🤖 AI-Powered Customer Support Chatbot

An intelligent, real-time AI-based customer support chatbot designed to handle FAQs, guided support flows, and smart fallback responses using NLP and conversational AI.
This project was developed as Task 3 under the @Future Interns program.

📌 Project Overview

Customer support is a critical part of any digital business. This chatbot automates customer interactions by understanding user intent, extracting key entities, and responding with accurate, context-aware answers in real time.

The chatbot can be deployed on:

🌐 Websites

✨ Features

✅ Real-time customer query handling

✅ NLP-based intent & entity recognition

✅ Predefined FAQs and support flows

✅ Smart fallback handling for unknown queries

✅ Multi-platform deployment support

✅ Scalable and customizable chatbot architecture

🧠 Skills Gained

Conversational Design

Natural Language Processing (NLP)

Intent & Entity Recognition

Chatbot Training & Deployment

AI-powered Customer Support Automation

| Category           | Tools                                   |
| ------------------ | --------------------------------------- |
| Chatbot Frameworks | Dialogflow / Rasa                       |
| AI Model           | OpenAI GPT                              | 
| Dataset            | Customer Support Conversations (Kaggle) |
| Language           | Python                                  |


📂 Dataset

Source: Kaggle – Customer Support Conversations

Usage:

Training intents

Creating FAQ responses

Improving fallback accuracy

🏗️ Project Architecture
customer-support-chatbot/
│
├── __pycache__/              # Python cache files (auto-generated)
│
├── static/                   # Static assets (CSS, JS, images)
│
├── templates/                # HTML templates for chatbot UI
│   └── index.html
│
├── app.py                    # Main Flask application (routes & chatbot logic)
│
├── utils.py                  # Helper functions (NLP processing, responses, fallback handling)
│
├── training.pdf              # Chatbot training/reference document
│
├── infinite_uploads.pdf      # Sample uploaded customer support data
│
├── requirements.txt          # Project dependencies
│
└── README.md                 # Project documentation

🚀 How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/your-username/customer-support-chatbot.git
cd customer-support-chatbot

2️⃣ Install Dependencies
pip install -r requirements.txt

Run Python App
python app.py