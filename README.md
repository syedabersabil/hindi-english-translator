# 🌍 Hindi ↔ English Translator

An AI-powered bidirectional translator between Hindi and English using Groq's Llama 3.3 70B model.

## Features

- **Bidirectional Translation**: Hindi to English and English to Hindi
- **Streaming Responses**: Real-time translation as it's generated
- **Beautiful UI**: Modern, responsive design
- **Example Phrases**: Quick-start examples
- **Lightweight**: Only 2 dependencies, <20MB
- **Serverless**: Deploys on Vercel

## Tech Stack

- **Backend**: Python Flask
- **AI Model**: Groq Llama 3.3 70B
- **Deployment**: Vercel serverless functions

## Local Setup

1. Clone the repository:
```bash
git clone https://github.com/syedabersabil/hindi-english-translator.git
cd hindi-english-translator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set environment variable:
```bash
export GROQ_API_KEY="your_groq_api_key"
```

4. Run the app:
```bash
python api/index.py
```

5. Open http://localhost:5000

## Deploy on Vercel

1. Go to [vercel.com](https://vercel.com) and sign in
2. Click **"Add New Project"**
3. Import **syedabersabil/hindi-english-translator**
4. Add environment variable:
   - `GROQ_API_KEY` = your Groq API key
5. Click **Deploy**

## How to Use

1. **Select Direction**: Choose Hindi to English or English to Hindi
2. **Enter Text**: Type or paste text in the input box
3. **Click Translate**: Get AI-powered translation
4. **Try Examples**: Click example phrases to see it in action

## Example Translations

**Hindi to English:**
- नमस्ते, आप कैसे हैं? → Hello, how are you?
- मैं भारत से हूं → I am from India

**English to Hindi:**
- Good morning → सुप्रभात
- Thank you → धन्यवाद

## API Endpoints

- `GET /` - Translator interface
- `POST /api/translate` - Translation endpoint
  - Body: `{"text": "...", "direction": "hindi-english" | "english-hindi"}`
- `GET /api/health` - Health check

## License

MIT
