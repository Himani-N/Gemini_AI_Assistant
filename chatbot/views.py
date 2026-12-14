from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .geminiai_service import get_ai_response
# Create your views here.
@api_view(["POST"]) 
def chat_with_ai(request): 
    user_message = request.data.get("message") 
    if not user_message: 
        return Response( 
            { 
                "error": "Message is required" 
            }, 
            status=400 
        ) 
    ai_reply = get_ai_response(user_message) 
    return Response({ 
        "user_message": user_message, 
        "ai_response": ai_reply 
    }) 

def chat_page(request):
    return render(request, 'chatbot/data.html')