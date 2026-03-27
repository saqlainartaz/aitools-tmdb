# AI x Movie Tools

A command-line application combining AI services and movie database access.

## Features

- **Movies CLI** - Browse, filter, and search movies/TV shows via TMDB
- **Chatbot** - AI conversations with session memory via Groq API  
- **WriterAI** - Rewrite text in chosen author's style

## Setup

1. Clone the repository
2. Create `.env` file with:
   ```
   GROQ_API_KEY=your_groq_api_key
   TMDB_API_KEY=your_tmdb_api_key
   ```
3. Install dependencies
4. Run: `python project`

## Usage

Select from the main menu:
- Movie CLI - Browse genres, search, and discover content
- Chatbot AI - Interactive conversations with memory
- Writer AI - Rewrite or continue text in author's style
- Check API Keys - Verify configuration
- Exit - Close application

## Tech Stack

- **Python** - Core language
- **Groq API** - AI/LLM services
- **TMDB API** - Movie database
- **OpenAI SDK** - API client

## License

MIT