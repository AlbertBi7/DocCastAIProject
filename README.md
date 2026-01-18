# DocCastAI

DocCastAI is an AI-powered web application that transforms documents into engaging podcast episodes. Using Groq API for intelligent summarization and script generation, combined with Piper TTS for natural-sounding audio, DocCastAI makes it easy to convert PDFs and DOCX files into listenable content.

## Features

- **Document Upload**: Support for PDF and DOCX file formats
- **AI Summarization**: Intelligent content extraction using Groq API
- **Podcast Script Generation**: Conversational script creation optimized for audio
- **Text-to-Speech**: High-quality audio generation using Piper TTS engine
- **Streamlit Interface**: Clean, user-friendly web application
- **Audio Playback**: Built-in audio player for immediate listening

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd DocCastAI
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your Groq API key:
   - Obtain an API key from [Groq Console](https://console.groq.com/)
   - Configure the API key in your environment or config file

4. Run the application:
   ```bash
   streamlit run app.py
   ```

## Usage

1. Open the Streamlit app in your browser
2. Upload a PDF or DOCX document
3. Click "Process Document" to generate the summary
4. Review and optionally edit the generated podcast script
5. Generate audio and listen to your podcast episode

## Project Structure

```
DocCastAI/
├── app.py                 # Main Streamlit application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── core/                  # Core functionality
│   ├── input_handler.py   # Document processing
│   ├── summarizer.py      # AI-powered summarization
│   ├── script_generator.py# Podcast script creation
│   └── script_editor.py   # Script editing utilities
├── services/              # External service integrations
│   └── llm_client.py      # Google Gemini API client
├── tts/                   # Text-to-speech components
│   └── engine.py          # Piper TTS integration
└── outputs/               # Generated content storage
    ├── audio/             # Audio files
    ├── scripts/           # Generated scripts
    └── summaries/         # Document summaries
```

## Dependencies

- streamlit: Web application framework
- pdfplumber: PDF text extraction
- python-docx: DOCX document processing
- groq: Groq API integration
- pyttsx3: Text-to-speech (fallback)
- Piper TTS: High-quality neural TTS engine

