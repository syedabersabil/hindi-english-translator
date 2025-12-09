from flask import Flask, render_template_string, request, jsonify, Response
import os

app = Flask(__name__)

# API Key
GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')

if GROQ_API_KEY:
    try:
        from groq import Groq
        client = Groq(api_key=GROQ_API_KEY)
    except Exception as e:
        print(f"Error initializing Groq: {e}")
        client = None
else:
    client = None
    print("Warning: GROQ_API_KEY not set")

# HTML Template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hindi ↔ English Translator</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', system-ui, sans-serif;
        }
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            max-width: 1000px;
            width: 100%;
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
        }
        .header p {
            opacity: 0.9;
            font-size: 1.1rem;
        }
        .translator-container {
            padding: 30px;
        }
        .language-selector {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 20px;
            margin-bottom: 30px;
        }
        .lang-box {
            padding: 12px 30px;
            border-radius: 25px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            border: 2px solid #e9ecef;
        }
        .lang-box.active {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-color: #667eea;
        }
        .swap-btn {
            background: white;
            border: 2px solid #667eea;
            color: #667eea;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            font-size: 1.5rem;
            cursor: pointer;
            transition: all 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .swap-btn:hover {
            background: #667eea;
            color: white;
            transform: rotate(180deg);
        }
        .translation-area {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 20px;
        }
        .text-section {
            display: flex;
            flex-direction: column;
        }
        .text-section label {
            font-weight: 600;
            margin-bottom: 10px;
            color: #495057;
            font-size: 1rem;
        }
        textarea {
            width: 100%;
            min-height: 250px;
            padding: 15px;
            border: 2px solid #e9ecef;
            border-radius: 15px;
            font-size: 1rem;
            resize: vertical;
            outline: none;
            font-family: 'Segoe UI', system-ui, sans-serif;
        }
        textarea:focus {
            border-color: #667eea;
        }
        #outputText {
            background: #f8f9fa;
        }
        .btn-container {
            display: flex;
            gap: 10px;
            justify-content: center;
        }
        .translate-btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 15px 40px;
            border-radius: 25px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s;
        }
        .translate-btn:hover {
            transform: translateY(-2px);
        }
        .translate-btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }
        .clear-btn {
            background: white;
            color: #667eea;
            border: 2px solid #667eea;
            padding: 15px 40px;
            border-radius: 25px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
        }
        .clear-btn:hover {
            background: #f8f9fa;
        }
        .loading {
            display: none;
            text-align: center;
            margin: 20px 0;
        }
        .loading.active {
            display: block;
        }
        .dot {
            display: inline-block;
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: #667eea;
            margin: 0 3px;
            animation: bounce 1.4s infinite ease-in-out both;
        }
        .dot:nth-child(1) { animation-delay: -0.32s; }
        .dot:nth-child(2) { animation-delay: -0.16s; }
        @keyframes bounce {
            0%, 80%, 100% { transform: scale(0); }
            40% { transform: scale(1); }
        }
        .examples {
            margin-top: 30px;
            padding: 20px;
            background: #e7f3ff;
            border-left: 4px solid #667eea;
            border-radius: 8px;
        }
        .examples h3 {
            color: #667eea;
            margin-bottom: 15px;
        }
        .example-item {
            padding: 10px 0;
            border-bottom: 1px solid #cbd5e0;
        }
        .example-item:last-child {
            border-bottom: none;
        }
        .example-btn {
            background: none;
            border: none;
            color: #667eea;
            cursor: pointer;
            text-align: left;
            padding: 5px 0;
            font-size: 0.95rem;
        }
        .example-btn:hover {
            text-decoration: underline;
        }
        .warning {
            padding: 15px;
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            margin-bottom: 20px;
            border-radius: 8px;
            color: #856404;
        }
        @media (max-width: 768px) {
            .translation-area {
                grid-template-columns: 1fr;
            }
            .header h1 {
                font-size: 1.8rem;
            }
            .language-selector {
                flex-direction: column;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌍 Hindi ↔ English Translator</h1>
            <p>AI-Powered Translation with Groq</p>
        </div>
        
        <div class="translator-container">
            {% if not api_key_set %}
            <div class="warning">
                <strong>⚠️ API Key Missing:</strong> Set GROQ_API_KEY in Vercel environment variables.
            </div>
            {% endif %}
            
            <div class="language-selector">
                <div class="lang-box active" id="hindiBox" onclick="setDirection('hindi-english')">Hindi → English</div>
                <button class="swap-btn" onclick="swapDirection()">⇄</button>
                <div class="lang-box" id="englishBox" onclick="setDirection('english-hindi')">English → Hindi</div>
            </div>
            
            <div class="translation-area">
                <div class="text-section">
                    <label id="inputLabel">Hindi Text:</label>
                    <textarea id="inputText" placeholder="यहां हिंदी में लिखें..."></textarea>
                </div>
                <div class="text-section">
                    <label id="outputLabel">English Translation:</label>
                    <textarea id="outputText" readonly placeholder="Translation will appear here..."></textarea>
                </div>
            </div>
            
            <div class="loading" id="loading">
                <span class="dot"></span>
                <span class="dot"></span>
                <span class="dot"></span>
            </div>
            
            <div class="btn-container">
                <button class="translate-btn" id="translateBtn" onclick="translate()">Translate</button>
                <button class="clear-btn" onclick="clearAll()">Clear</button>
            </div>
            
            <div class="examples">
                <h3>💡 Example Phrases:</h3>
                <div class="example-item">
                    <button class="example-btn" onclick="useExample('नमस्ते, आप कैसे हैं?')">Hindi: नमस्ते, आप कैसे हैं?</button>
                </div>
                <div class="example-item">
                    <button class="example-btn" onclick="useExample('मैं भारत से हूं और मैं हिंदी बोलता हूं।')">Hindi: मैं भारत से हूं और मैं हिंदी बोलता हूं।</button>
                </div>
                <div class="example-item">
                    <button class="example-btn" onclick="useExample('आपका दिन शुभ हो!')">Hindi: आपका दिन शुभ हो!</button>
                </div>
            </div>
        </div>
    </div>

    <script>
        let direction = 'hindi-english';

        function setDirection(dir) {
            direction = dir;
            const hindiBox = document.getElementById('hindiBox');
            const englishBox = document.getElementById('englishBox');
            const inputLabel = document.getElementById('inputLabel');
            const outputLabel = document.getElementById('outputLabel');
            const inputText = document.getElementById('inputText');
            
            if (dir === 'hindi-english') {
                hindiBox.classList.add('active');
                englishBox.classList.remove('active');
                inputLabel.textContent = 'Hindi Text:';
                outputLabel.textContent = 'English Translation:';
                inputText.placeholder = 'यहां हिंदी में लिखें...';
            } else {
                englishBox.classList.add('active');
                hindiBox.classList.remove('active');
                inputLabel.textContent = 'English Text:';
                outputLabel.textContent = 'Hindi Translation:';
                inputText.placeholder = 'Type in English...';
            }
            clearAll();
        }

        function swapDirection() {
            if (direction === 'hindi-english') {
                setDirection('english-hindi');
            } else {
                setDirection('hindi-english');
            }
        }

        function useExample(text) {
            document.getElementById('inputText').value = text;
            setDirection('hindi-english');
        }

        function clearAll() {
            document.getElementById('inputText').value = '';
            document.getElementById('outputText').value = '';
        }

        async function translate() {
            const inputText = document.getElementById('inputText').value.trim();
            const outputText = document.getElementById('outputText');
            const translateBtn = document.getElementById('translateBtn');
            const loading = document.getElementById('loading');

            if (!inputText) {
                alert('Please enter some text to translate!');
                return;
            }

            translateBtn.disabled = true;
            loading.classList.add('active');
            outputText.value = '';

            try {
                const response = await fetch('/api/translate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text: inputText, direction: direction })
                });

                const reader = response.body.getReader();
                const decoder = new TextDecoder();
                let translation = '';

                while (true) {
                    const { value, done } = await reader.read();
                    if (done) break;
                    
                    const chunk = decoder.decode(value);
                    translation += chunk;
                    outputText.value = translation;
                }
            } catch (error) {
                outputText.value = 'Error: ' + error.message;
            }

            loading.classList.remove('active');
            translateBtn.disabled = false;
        }
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, api_key_set=bool(GROQ_API_KEY))

@app.route('/api/translate', methods=['POST'])
def translate():
    try:
        data = request.get_json()
        text = data.get('text', '')
        direction = data.get('direction', 'hindi-english')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        if not client:
            return Response("Error: GROQ_API_KEY not set", mimetype='text/plain')
        
        def generate():
            try:
                if direction == 'hindi-english':
                    prompt = f"""Translate the following Hindi text to English. Provide only the translation, no explanations.

Hindi: {text}

English:"""
                else:
                    prompt = f"""Translate the following English text to Hindi. Provide only the translation in Devanagari script, no explanations.

English: {text}

Hindi:"""
                
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.3,
                    max_completion_tokens=1024,
                    stream=True
                )
                
                for chunk in completion:
                    if chunk.choices[0].delta.content:
                        yield chunk.choices[0].delta.content
            except Exception as e:
                yield f"Error: {str(e)}"
        
        return Response(generate(), mimetype='text/plain')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def health():
    return jsonify({
        'status': 'ok',
        'api_key_set': bool(GROQ_API_KEY)
    })

if __name__ == '__main__':
    app.run(debug=True)
