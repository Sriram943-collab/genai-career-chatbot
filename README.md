# 🚀 AI Career Advisor Chatbot (Production-Ready GenAI System)

## 📑 Table of Contents
- [Project Overview](#project-overview)
- [Domain](#domain)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Key Features](#key-features)
- [Local Setup Instructions](#local-setup-instructions)
- [AWS EC2 Deployment](#aws-ec2-deployment)
- [Architecture Explanation ](#architecture-explanation)
- [Future Improvements](#future-improvements)

---

## Project Overview

The AI Career Advisor Chatbot is a production-ready, domain-specific conversational AI system built using the Google Gemini GenAI API.

It provides:
- Resume optimization guidance
- Interview preparation support
- Python developer roadmap
- Data science transition advice
- Career planning recommendations

The system follows real-world AI engineering best practices including modular architecture, secure API handling, prompt engineering, and AWS cloud deployment.

---

## Domain

Career Guidance & Professional Development

This chatbot simulates a real-world AI assistant that provides structured, actionable career advice.

---

## System Architecture

User  
↓  
Streamlit UI  
↓  
Backend Controller  
↓  
Prompt Engineering Module  
↓  
Gemini API (Google GenAI)  
↓  
Response Processing  
↓  
Memory Manager  
↓  
UI Rendering  

---

## Tech Stack

- Python 3.x  
- Streamlit  
- Google Gemini API (google-genai SDK)  
- Loguru (Logging)  
- python-dotenv  
- AWS EC2  
- Git & GitHub  

---

## Project Structure

genai-career-chatbot/  
│  
├── app.py  
├── config.py  
├── requirements.txt  
├── .env  
├── .gitignore  
│  
├── backend/  
│   ├── gemini_client.py  
│   ├── prompt_engine.py  
│   ├── memory_manager.py  
│   ├── logger.py  

---

## Key Features

### Gemini API Integration
- Secure API key via environment variables  
- Configurable temperature & token limits  
- Proper exception handling  
- Logging of API calls  

### Multi-Turn Conversation Memory
- Role-based memory (user / assistant)  
- Context preservation  
- Automatic trimming for token optimization  

### Advanced Prompt Engineering
- Structured system prompt  
- Domain constraints  
- Professional formatting rules  
- Context-aware response generation  

### Clean Architecture
- Separation of concerns  
- Modular backend design  
- Config-driven configuration  
- No hardcoded credentials  

### Interactive UI
- Chat-style interface  
- Clear chat functionality  
- Clean layout  
- Real-time response rendering  

### Cloud Deployment
- Hosted on AWS EC2  
- Public IP accessible  
- Port configuration (8501)  
- Production execution mode  

---

## Local Setup Instructions

1. Clone Repository:

git clone https://github.com/yourusername/genai-career-chatbot.git  
cd genai-career-chatbot  

2. Create Virtual Environment:

python -m venv venv  
venv\Scripts\activate (Windows)  
source venv/bin/activate (Linux/Mac)  

3. Install Dependencies:

pip install -r requirements.txt  

4. Add Gemini API Key:

Create a `.env` file and add:

GEMINI_API_KEY=your_api_key_here  

5. Run Application:

streamlit run app.py  

Open in browser:

http://localhost:8501  

---

## AWS EC2 Deployment

1. Launch Ubuntu EC2 instance  
2. Open port 8501 in Security Group  
3. Install Python & Git  
4. Clone repository  
5. Setup virtual environment  
6. Add `.env` file  
7. Run:



## Architecture Explanation 

This project follows a modular production architecture.

The Streamlit UI handles user interaction.  
The backend is separated into Gemini API handler, prompt engine, memory manager, and logging module.  
Prompt engineering enforces structured responses with domain constraints.  
Memory is role-based and trimmed to optimize token usage.  
The API key is secured using environment variables.  
The system is deployed on AWS EC2 to simulate real-world production hosting.

---

## Design Decisions

- Role-based memory for structured conversations  
- Token trimming to control API cost  
- Modular backend for maintainability  
- Environment variables for security  
- EC2 deployment to simulate production hosting  



---

## Future Improvements

- Persistent database memory  
- User authentication  
- Docker containerization  
- HTTPS secure deployment  
- Monitoring & analytics  

---
