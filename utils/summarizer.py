from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def summarize_text(text):
    """
    Summarize text using Groq API
    
    Args:
        text (str): The text to summarize
        
    Returns:
        str: The summarized text
    """
    try:
        # Initialize Groq client
        api_key = os.getenv('GROQ_API_KEY')
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        client = Groq(api_key=api_key)
        
        # Create a prompt for summarization
        prompt = f"""Please provide a concise summary of the following text. 
        Focus on the main points and key information. 
        Keep the summary clear and well-structured.
        
        Text to summarize:
        {text}
        
        Summary:"""
        
        # Call Groq API
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant that provides clear and concise summaries of text documents."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model="llama-3.1-8b-instant",  # Using a fast model for summarization
            temperature=0.3,
            max_tokens=1000
        )
        
        # Extract and return the summary
        summary = chat_completion.choices[0].message.content
        return summary.strip()
        
    except Exception as e:
        raise Exception(f"Error during summarization: {str(e)}")


