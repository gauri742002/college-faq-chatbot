# College FAQ Chatbot 🎓

## Project Description
An AI-powered chatbot that answers college-related frequently asked 
questions using Groq API and Flask web framework.

## Tech Stack
| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Flask | Web framework for the chatbot UI |
| Groq API | AI model for generating responses |
| HTML/CSS | Chat interface design |
| JavaScript | Sending and receiving messages |
| python-dotenv | Loading API key securely |

## Project Structure
```
college_faq_bot/
├── Templates/
│   └── index.html       # Chat UI
├── app.py               # Main Flask application
├── intent.json          # 10 intents knowledge base
├── requirements.txt     # Required libraries
└── README.md            # This file
```

## Setup Instructions

### Step 1 - Install Python
Download and install Python 3 from https://python.org

### Step 2 - Install required libraries
```
pip install flask groq python-dotenv
```

### Step 3 - Get Groq API Key
1. Go to https://console.groq.com
2. Sign up with Gmail
3. Go to API Keys section
4. Create new API key (starts with gsk_)
5. Copy the key

### Step 4 - Create .env file
Create a file named .env in the project folder and add:
```
GROQ_API_KEY=your_groq_api_key_here
```

### Step 5 - Run the app
```
python app.py
```

### Step 6 - Open in browser
```
http://localhost:5000
```

## Supported Topics (10 Intents)
| # | Intent | Example Questions |
|---|---|---|
| 1 | Greeting | hi, hello, namaste |
| 2 | Admission | how to apply, eligibility criteria |
| 3 | Fees | fee structure, tuition fees |
| 4 | Courses | what courses, which departments |
| 5 | Timetable | class schedule, college hours |
| 6 | Exams | exam dates, when are results |
| 7 | Hostel | is hostel available, hostel fees |
| 8 | Library | library timings, how many books |
| 9 | Placement | placement record, which companies |
| 10 | Contact | phone number, college email |

## Fallback Handling
Any question not related to college topics is handled 
gracefully with a polite fallback message:
"I can only answer college-related questions. Please ask 
about admissions, fees, courses, hostel, exams, library, 
placements or contact info."

## Features
- Multi-turn conversation support (remembers chat history)
- Clean and responsive chat interface
- Bot typing indicator
- Enter key support for sending messages
- Auto scroll to latest message
- Fallback for unrecognized inputs

## AI Model Used
- Provider: Groq Cloud
- Model: llama-3.3-70b-versatile
- Approach: API-based with system prompt engineering

## How It Works
1. Student types a question in the chat UI
2. Flask receives the message
3. System prompt + intents knowledge base sent to Groq API
4. Groq AI generates a relevant response
5. Response displayed in the chat window
6. Conversation history maintained for context

## Demo
- Run python app.py
- Open http://localhost:5000
- Ask any college related question