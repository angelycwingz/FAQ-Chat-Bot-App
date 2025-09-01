# FAQ Chat Bot App

## Project Overview
The FAQ Chat Bot App is a project designed to provide users with a chatbot interface capable of answering frequently asked questions. The application is built using a FastAPI backend and a Python-based frontend.

## Features
- **Chatbot Functionality**: Users can interact with the chatbot to get answers to common questions.
- **FastAPI Backend**: Handles the chatbot logic and API endpoints.
- **Python Frontend**: Provides a simple user interface for interacting with the chatbot.

## Project Structure
```
backend/
    chatbot.py       # Contains chatbot logic and functionality
    main.py          # Entry point for the FastAPI application
    schemas.py       # Defines data models and schemas
    __pycache__/     # Compiled Python files
frontend/
    app.py           # Frontend application logic
```

## Requirements
- Python 3.10 or higher
- FastAPI
- Any additional dependencies listed in `requirements.txt` (if applicable)

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd FAQ-Chat-Bot-App
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application
### Backend
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```
3. The API will be available at `http://127.0.0.1:8000`.

### Frontend
1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Run the frontend application:
   ```bash
   python app.py
   ```

## Usage
1. Open your browser and navigate to the frontend application.
2. Interact with the chatbot by typing your questions.
3. The chatbot will respond with answers fetched from the backend.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Author
Aditya Tandon
