import os
from dotenv import load_dotenv
from google import generativeai as genai
# TODO: Import SYSTEM_PROMPT from utils.config
from utils.config import SYSTEM_PROMPT

# TODO: Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

class LLMClient:
    
    def __init__(self, api_key=None):
         # TODO: Initialize the API key
        self.api_key = api_key or GEMINI_API_KEY
        if not self.api_key:
            raise ValueError("API key is required")

        # TODO: Initialize the genai Client
        genai.configure(api_key=self.api_key)
       
    
    def call_api(self, user_query):
         # TODO: Format the prompt with user query
        prompt = SYSTEM_PROMPT.replace("{user_query}", user_query)
        
        # TODO: Make API call to llm
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)

        # TODO: Handle empty or None response
        if not response or not response.text:
            return "Sorry, I couldn't generate a response."
        
        # TODO: Return the response text
        return response.text.strip()

def answer_student_query(query):
    # TODO: Create LLMClient instance
    client = LLMClient()
    # TODO: Call client.call_api(query)
    response = client.call_api(query)
    # TODO: Handle exceptions and return error message
    return response
    

def main():
    """Main function to demonstrate the movie recommendation assistant."""
    print("Movie Recommendation Assistant")
    print("=" * 50)
    
    sample_queries = [
        "I want to watch a good action movie tonight",
        "Recommend me something funny",
        "What's a good sci-fi movie?",
        "I'm in the mood for horror",
        "What's the weather like today?"
    ]
    
    for query in sample_queries:
        print(f"\nQuery: {query}")
        response = answer_student_query(query)
        print(f"Response: {response}")
        print("-" * 40)

if __name__ == "__main__":
    main()
    
