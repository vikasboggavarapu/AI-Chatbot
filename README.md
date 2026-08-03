# AI Chatbot

An AI-powered chatbot built using React for the frontend and FastAPI for the backend. The application integrates with the Groq API to generate intelligent responses using a Large Language Model (LLM). This project demonstrates how to build a full-stack AI application by connecting a modern web interface with Python backend and an external AI service.

---

# Features

* 🤖 AI-powered conversational chatbot
* ⚡ Fast responses using the Groq API
* 🎨 Responsive React user interface
* 🚀 REST API built with FastAPI
* 🔒 Secure API key management using environment variables
* 📡 Frontend and backend communication via HTTP requests
* 📂 Clean and modular project structure

---

# Tech Stack

## Frontend

* React
* JavaScript
* HTML
* CSS

## Backend

* Python
* FastAPI
* Uvicorn

## AI

* Groq API
* OpenAI(gpt-oss-120b)

## Development Tools

* Git
* GitHub
* Visual Studio Code

---

# Project Structure

```text
ai-chatbot/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── .env
│   └── ...
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
│
├── .gitignore
├── README.md
└── LICENSE
```

---

# Architecture / Workflow

```text
                    User
                      │
                      ▼
           React Frontend (UI)
       (User types a message)
                      │
          HTTP POST Request (/chat)
                      │
                      ▼
            FastAPI Backend
                 (app.py)
                      │
       Extract user's message
                      │
                      ▼
          Groq Python SDK
        (API call to Groq)
                      │
                      ▼
        Groq AI Model (openai/gpt-oss-120b)
      Generates the AI response
                      │
          Returns generated text
                      │
                      ▼
            FastAPI Backend
        Sends JSON response back
                      │
                      ▼
           React Frontend (UI)
      Displays the chatbot response
```

### Workflow

1. The user enters a message in the React interface.
2. React sends a POST request to the FastAPI backend.
3. FastAPI receives the request and extracts the user's prompt.
4. The backend calls the Groq API using the Groq Python SDK.
5. The openai/gpt-oss-120b model processes the prompt and generates a response.
6. The Groq API returns the generated response.
7. FastAPI sends the response back to the frontend in JSON format.
8. React displays the AI-generated response to the user.

---

# Installation

## Clone the Repository

---

## Backend Setup

Navigate to the backend directory.

```bash
cd backend
```

Create a virtual environment.

```bash
python -m venv venv
```

### Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Start the FastAPI server.

```bash
uvicorn app:app --reload
```

The backend will run at:

```
http://127.0.0.1:8000
```

---

## Frontend Setup

Open another terminal.

```bash
cd frontend
```

Install dependencies.

```bash
npm install
```

Start the React development server.

```bash
npm run dev
```

or

```bash
npm start
```

depending on your React setup.

The frontend will run at:

```
http://localhost:5173
```

or

```
http://localhost:3000
```

---

# Environment Variables

Create a `.env` file inside the `backend` directory.

```env
GROQ_API_KEY=your_groq_api_key
```

> **Note:** Never commit your `.env` file to GitHub. Make sure it is listed in your `.gitignore`.

---

# API Endpoint

### POST `/chat`

#### Request

```json
{
  "message": "Hello"
}
```

#### Response

```json
{
  "response": "Hi! How can I help you today?"
}
```

---

# Screenshots

Add screenshots of your application here.

```
screenshots/
│
├── home.png
├── chat-interface.png
└── ai-response.png
```

Example:

```md
## Home Page

![Home](screenshots/home.png)

## Chat Interface

![Chat](screenshots/chat-interface.png)

## AI Response

![Response](screenshots/ai-response.png)
```

---

# Future Improvements

* Store chat history
* User authentication
* Multiple AI model support
* Streaming AI responses
* Markdown rendering
* Docker containerization
* Database integration
* Conversation export feature

---

# What I Learned

Through this project, I gained practical experience in:

* Building REST APIs using FastAPI
* Developing responsive user interfaces with React
* Connecting a frontend application to a Python backend
* Integrating third-party AI services using the Groq API
* Managing API keys securely using environment variables
* Organizing a full-stack project with a clean folder structure
* Using Git and GitHub for version control

---

# License

This project is licensed under the MIT License. Feel free to use and modify it for learning purposes.
