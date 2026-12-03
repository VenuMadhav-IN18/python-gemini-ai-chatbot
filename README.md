Python Gemini AI Chatbot
A beginner-friendly terminal chatbot built with Python and Google's Gemini API. The project demonstrates how to connect a Python application to an LLM, maintain conversation context, apply system instructions, and stream responses.
Features
- Gemini API integration using the official google-genai SDK
- Continuous conversation through a Python while loop
- Conversation history maintained during the running session
- System instructions to guide the assistant's behaviour
- Streaming responses displayed as they are generated
- Exit commands (exit and quit)
- Basic exception handling
Tech Stack
- Python
- Google Gemini API
- google-genai
- python-dotenv
Project Structure
python-gemini-ai-chatbot/
├── chatbot.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
Prerequisites
- Python 3.9 or a compatible newer version
- A Gemini API key from Google AI Studio
- Internet connection
Installation
1. Clone the repository:
   git clone YOUR_GITHUB_REPOSITORY_URL
   cd python-gemini-ai-chatbot
2. Create and activate a virtual environment.
   Windows:
   python -m venv venv
   venv\Scripts\activate
   macOS / Linux:
   python -m venv venv
   source venv/bin/activate
3. Install dependencies:
   pip install -r requirements.txt
API Key Configuration
1. Create a Gemini API key in Google AI Studio.
2. Copy .env.example and rename the copy to .env.
3. Add your key to the .env file:
   GEMINI_API_KEY=your_actual_api_key
Security: Never commit your .env file or expose your API key in screenshots, source code, or public repositories. The .gitignore file excludes .env.
Run the Chatbot
Run:
python chatbot.py
Enter a message when prompted. Type exit or quit to end the session.
Model configuration: In chatbot.py, replace YOUR_AVAILABLE_GEMINI_MODEL with a model ID currently supported by your Gemini API account. Model availability can change.

How It Works
1. Python loads the API key from the .env file.
2. The Gemini client is initialized.
3. The user enters a message in the terminal.
4. The message is added to the conversation history.
5. The conversation history and system instructions are sent to Gemini.
6. Gemini streams the response in chunks.
7. The chunks are displayed and combined into one response.
8. The complete assistant response is added to conversation history.
Current Limitations
- This is a command-line application; it does not include a graphical frontend.
- Conversation history is stored in memory and is lost when the program exits.
- The full conversation is sent with each request, so long sessions may use more tokens.
- Error handling is basic and can be improved for production use.
Future Improvements
- Add a Streamlit user interface.
- Save conversation history to a database or file.
- Add a command to clear conversation history.
- Add configurable chatbot personalities.
- Build a document question-answering chatbot using RAG.
- Create a LangChain version of the chatbot.
Learning Outcomes
Through this project, I practised:
- Calling an LLM through an API from Python
- Working with environment variables and API keys
- Using loops and conditional statements for interactive applications
- Managing conversational context with lists and dictionaries
- Applying system instructions
- Handling streamed model responses
- Handling runtime exceptions
License
This project is intended for learning and portfolio demonstration. Add a license if you want to specify reuse permissions.
