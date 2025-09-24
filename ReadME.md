# Fun Compliments & Motivation App
    ~~ A simple Flask web application that generates fun compliments and motivational messages for users using the OpenAI API. Includes dynamic history tracking, colorful and animated messages, and fallback defaults when the API quota is exceeded.




# Features
    ~ Generate Compliments or Motivations: Enter a name and choose between a compliment or motivational message.

# History Tracking:
    ~  Shows previous messages for the current use to see they are not alone.

# Colorful and Animated Messages:
    ~ Compliments and motivations pop in with a fun animation.

# Fallback Defaults: 
    ~ If the OpenAI API quota is exceeded, the app will return a random default message so the experience is uninterrupted.

# Toggle History:
    ~ Users can show or hide their previous messages.




# Setup Instructions

    ~ Clone the repository:

## git clone <your-repo-url>
    ~  cd MiniHack2025


# Create and activate a virtual environment:

    ~ python -m venv .venv
    ~ Windows PowerShell

    ~ .\.venv\Scripts\activate
    ~ Linux / macOS
    ~ source .venv/bin/activate

# Install dependencies:

    ~ pip install -r requirements.txt

    ~ Set your OpenAI API key:

    ~ Option 1: Directly in app.py (not recommended for production):

    ~ client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

    ~ Option 2: Using environment variables (recommended):

    ~ set OPENAI_API_KEY=your_api_key  # Windows
    ~ export OPENAI_API_KEY=your_api_key  # Linux/macOS

    Optionally, use a .env file with python-dotenv:

#   OPENAI_API_KEY=your_api_key

    Running the App
    python app.py
    Then open your browser and go to:

##   http://127.0.0.1:5000

# How It Works

    ~~ The user enters their name and selects a category (Compliment or Motivation).

    ~~ The form submits via JavaScript using fetch to the /generate endpoint.

    ~~ The backend calls the OpenAI API to generate a message.

    ~~ If the API call fails due to exceeding quota (429 error), the backend randomly selects a message from predefined default compliments or motivations.

    ~~ The message is displayed in the result box with a colorful gradient and pop-in animation.

    ~~ The message is saved in session history for the user. History can be toggled to show or hide.


#   Default Messages (Fallbacks)
##  Compliments

    "You're amazing, keep shining!"

    "Your positivity is infectious!"

    "You're a true inspiration!"

    "You have a fantastic sense of humor!"

    "Keep being your awesome self!"

#   Motivations

    "You can achieve anything you set your mind to!"

    "Believe in yourself, always!"

    "Every challenge is an opportunity to grow!"

    "Keep pushing forward, success is near!"

    "You’ve got this!"

### These defaults ensure that the user still receives a meaningful and fun response, even if OpenAI quota is exceeded.

#   Enhancements & Notes

    Messages pop in with CSS animations for a fun user experience.

    History shows the latest user’s name: Alice's History.

    Session-based history ensures messages persist while the browser session is active.

    Colors differentiate compliments (warm gradient) and motivations (cool gradient).

