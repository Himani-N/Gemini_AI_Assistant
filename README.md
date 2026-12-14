# Gemini AI Assistant 

A web-based AI chatbot built using **Python, Django, HTML, CSS, JavaScript, and the Google Gemini API**. This application allows users to interact with Google's Gemini AI model through a simple and user-friendly chat interface.

##  Features

- Interactive AI-powered chatbot.
- Integration with Google Gemini API.
- User-friendly chat interface.
- Real-time question-and-answer interaction.
- Django backend for handling user requests.
- Dynamic responses from the Gemini AI model.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Google Gemini API | AI-powered responses |
| HTML5 | Web page structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend interactions |

##  Project Structure

```text
Gemini_AI_Assistant/
│
├── chatbot/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── geminiai_service.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── geminiai_assistant/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
│   └── chatbot/
│       └── data.html
│
├── .gitignore
├── manage.py
└── requirements.txt
```

##  Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Himani-N/Gemini_AI_Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd Gemini_AI_Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API Key

Generate an API key through Google AI Studio:

https://aistudio.google.com/

Store your API key securely in a `.env` file in the project root.

Example:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Make sure your Django application reads the key from the environment. Never upload your actual API key to GitHub.

### 7. Run Database Migrations

```bash
python manage.py migrate
```

### 8. Start the Django Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/api/data/
```

##  How It Works

1. The user enters a question in the chatbot interface.
2. The frontend sends the request to the Django backend.
3. Django processes the request and communicates with the Google Gemini API.
4. Gemini generates an AI-powered response.
5. The response is returned and displayed in the chat interface.

##  Security

- Store API keys in environment variables.
- Do not commit `.env` files.
- Keep Django's `SECRET_KEY` secure.
- Do not expose sensitive credentials in public repositories.

##  Author

**Himani Nimmakayala**

- GitHub: https://github.com/Himani-N

##  Repository

https://github.com/Himani-N/Gemini_AI_Assistant

---

⭐ If you find this project useful, consider giving it a star on GitHub!
