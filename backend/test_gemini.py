import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Check if API key exists
api_key = os.getenv('GEMINI_API_KEY')
print(f"API Key: {api_key}")

if not api_key:
    print("ERROR: GEMINI_API_KEY not found in environment variables")
    print("Please make sure you have a .env file with GEMINI_API_KEY=your_key_here")
else:
    try:
        # Try to configure Gemini
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-pro-latest')
        
        # Test with a simple prompt
        response = model.generate_content("Hello, how are you?")
        print("SUCCESS: Gemini API is working!")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        print("Please check if your API key is valid")