import os
import PyPDF2
import re
from typing import List, Dict
from openai import OpenAI

class MedicalChatbot:
    def __init__(self, pdf_path: str, api_key: str):
        self.pdf_path = pdf_path
        self.api_key = api_key
        self.text_content = ""
        self.load_pdf()
    
    def load_pdf(self):
        """Extract text from PDF"""
        print(f"Loading PDF: {self.pdf_path}")
        try:
            with open(self.pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text_content = ""
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text_content += page.extract_text()
                self.text_content = text_content
                print(f"PDF loaded successfully. Total pages: {len(pdf_reader.pages)}")
        except Exception as e:
            print(f"Error loading PDF: {str(e)}")
            self.text_content = "Medical reference content could not be loaded."
    
    def search_in_pdf(self, query: str, max_chars: int = 2000) -> str:
        """Search for relevant content in the PDF"""
        if not self.text_content:
            return "No medical content available."
        
        # Simple keyword-based search
        query_words = query.lower().split()
        relevant_sections = []
        
        # Split text into sentences
        sentences = re.split(r'[.!?]', self.text_content)
        
        for sentence in sentences:
            sentence_lower = sentence.lower()
            score = sum(1 for word in query_words if word in sentence_lower)
            if score > 0:
                relevant_sections.append(sentence.strip())
        
        # Combine relevant sections
        if relevant_sections:
            combined = " ".join(relevant_sections)
            return combined[:max_chars]
        else:
            # Return general medical context if no direct matches
            return self.text_content[:1500]
    
    def chat(self, user_message: str, chat_history: List[Dict] = None) -> str:
        """Process user message with OpenRouter API"""
        try:
            # Extract relevant context from PDF
            pdf_context = self.search_in_pdf(user_message)
            
            # Prepare messages for the API
            messages = [
                {
                    "role": "system",
                    "content": f"""You are a helpful medical assistant. Use the following medical information from Gale Medicine to answer questions accurately.
                    
Medical Context from Gale Medicine:
{pdf_context}

Instructions:
1. Base your answers primarily on the medical context provided above.
2. If the answer isn't in the context, say "Based on the available medical information, I cannot find specific details about this. Please consult a healthcare professional."
3. Always emphasize that you're not a doctor and this is for informational purposes only.
4. Keep answers clear and concise.
5. If asked about symptoms, treatments, or diagnoses, always recommend consulting a healthcare professional."""
                }
            ]
            
            # Add chat history if available
            if chat_history:
                for msg in chat_history[-4:]:  # Last 4 messages for context
                    messages.append({"role": msg["role"], "content": msg["content"]})
            
            # Add current user message
            messages.append({"role": "user", "content": user_message})
            
            # Create OpenRouter client
            client = OpenAI(
                api_key=self.api_key,
                base_url="https://openrouter.ai/api/v1"
            )
            
            # Call OpenRouter API
            response = client.chat.completions.create(
                model="openai/gpt-3.5-turbo",
                messages=messages,
                max_tokens=800,
                temperature=0.3,
                extra_headers={
                    "HTTP-Referer": "http://localhost:5000",
                    "X-Title": "Medical AI Chatbot"
                }
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error in chat: {str(e)}")
            return f"I apologize, but I’m currently unable to access support information. Please try again shortly. Please try again. Error: {str(e)}"