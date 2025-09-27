import os
from typing import Optional
from dotenv import load_dotenv
from google import generativeai as genai
from utils.config import SYSTEM_PROMPT

# TODO: Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")



class LLMClient:
    """Client for interacting with Gemini API for campus event Q&A."""
    
    def __init__(self, api_key: Optional[str] = None):
        # TODO: Initialize the API key
        self.api_key = api_key or GEMINI_API_KEY
        if not self.api_key:
            raise ValueError("API key is required")

        # TODO: Initialize the genai Client
        genai.configure(api_key=self.api_key)

    def call_api(self, user_query: str) -> str:
        """Call Gemini API with system prompt and user query."""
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


def answer_student_query(query: str) -> str:
    """Answer a student's query about campus events."""
    # TODO: Create llmClient instance
    llm_client = LLMClient()
    # TODO: Call the API
    try:
        response = llm_client.call_api(query)
    except Exception as e:
        return f"Error: {e}"

    return response


def main():
    """Main function to demonstrate the API calling functionality."""
    test_queries = [
        "When is the Tech Fest happening?",
        "Where is the Career Fair located?",
        "Tell me about the Hackathon",
        "What's the schedule for the Music Concert?",
        "Tell me a joke",  # Non-event query
        "What's the weather like?"  # Non-event query
    ]
    
    print("Campus Event Q&A Assistant")
    print("=" * 40)
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        result = answer_student_query(query)
        print(f"Response: {result}")
        print("-" * 40)


if __name__ == "__main__":
    main()
