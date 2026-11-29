# CineSage AI – Your Movie Assistant

CineSage AI is a friendly movie buddy built with generative AI. It can chat with you about films and pull out key details from movie descriptions.

## What It Does

**Chat with CineSage** – Ask anything about movies and get natural, conversational answers. It remembers what you've talked about during your session.

**Extract Movie Details** – Paste a movie description or notes, and CineSage will pull out the important info: title, director, cast, genre, runtime, rating, and a short summary.

## How to Use It

1. **Paste a movie description** in the text area (or chat with CineSage in the other tab)
2. **Click "Extract details"** 
3. **Read the results** – CineSage shows the movie info as simple text, no JSON needed

## Setup

1. Get a Google AI Studio API key: https://aistudio.google.com/
2. Create a `.env` file with your key:
   ```
   GOOGLE_API_KEY=your_key_here
   GEMINI_MODEL=your_model_name
   ```
3. Install what you need: `pip install -r requirements.txt`
4. Run it: `streamlit run app.py`

The app will open in your browser. No JSON parsing required – just readable movie facts.

## Techy Bits (for curious folks)

- Built with Python, Streamlit, and LangChain
- Uses Google's Gemini API
- Movie details are structured with Pydantic
- Prompt templates keep the AI on track

## Future Ideas

- Connect to movie databases
- Build a recommendation engine
- Upload PDFs or documents
- Save chat history

Made by Pousali Ghosh, M.Sc. Computer Science student at University of Calcutta. This is a learning project to explore generative AI, LLM integration, and prompt engineering.

---

*This project is developed as a learning project to explore Generative AI, LLM integration, prompt engineering, LangChain, and structured data extraction.*