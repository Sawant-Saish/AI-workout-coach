import google.generativeai as genai
import os

# Initialize model as None
model = None

def configure_gemini():
    global model
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables")
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-pro-latest')
    return model

def get_model():
    global model
    if model is None:
        model = configure_gemini()
    return model

def generate_dating_message(user_profile, match_profile, conversation_context, tone):
    try:
        model = get_model()
        
        prompt = f"""
        You are an AI wingman helping someone craft a message for a dating app.
        
        User's profile: {user_profile}
        Match's profile: {match_profile}
        Conversation context: {conversation_context}
        Desired tone: {tone}
        
        Create a short, engaging message that matches the desired tone and is likely to get a response.
        Keep it under 2 sentences and make it feel natural and authentic.
        """
        
        response = model.generate_content(prompt)
        return response.text.strip()
        
    except Exception as e:
        return f"Error generating message: {str(e)}"