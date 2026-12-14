from google import genai 
from django.conf import settings 
 
client = genai.Client( 
    api_key=settings.GEMINI_API_KEY 
) 
def get_ai_response(user_message): 
    try: 
        response = client.models.generate_content( 
            model="gemini-3.6-flash", 
            contents=[ 
                { 
                    "role": "user", 
                    "parts": [ 
                        { 
                            "text": ( 
                                "You are a helpful AI assistant. " 
                                "Answer clearly and simply.\n\n" 
                                f"User: {user_message}" 
                            ) 
                        } 
                    ] 
                } 
            ] 
        ) 
        return response.text 
 
    except Exception as e: 
        return f"Error: {str(e)}"