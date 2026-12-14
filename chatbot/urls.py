from django.contrib import admin
from django.urls import path
from chatbot.views import chat_with_ai, chat_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', chat_page, name='home'),
    path('chat/', chat_with_ai, name='chat_with_ai'),
    path('data/', chat_page, name='chat_page'),
]