from flask import Flask, request, render_template
import jieba
import pinyin
from deep_translator import GoogleTranslator
import re

app = Flask(__name__, template_folder='../templates')

# Initialize translator
translator = GoogleTranslator(source='zh-CN', target='en')

@app.route('/', methods=['GET', 'POST'])
def home():
    # Show test page if opened in browser
    if request.method == 'GET':
        return render_template('table.html', data=None)

    # Handle incoming data (JSON from iPhone, Form from Browser)
    if request.is_json:
        raw_text = request.json.get('text', '')
    else:
        raw_text = request.form.get('text', '')

    if not raw_text:
        return "No text provided", 400

    # 1. Segment text
    seg_list = jieba.cut(raw_text, cut_all=False)
    
    results = []
    
    for word in seg_list:
        word = word.strip()
        
        # 2. FILTER: Check if word contains Chinese characters (Unicode range)
        # If it's English, numbers, or symbols, this returns None and we skip it.
        if word and re.search(r'[\u4e00-\u9fff]', word):
            
            # Get Pinyin
            py = pinyin.get(word)
            
            # Get Definition
            try:
                definition = translator.translate(word)
            except:
                definition = "..."

            results.append({
                "hanzi": word,
                "pinyin": py,
                "def": definition
            })

    # 3. Return the HTML table
    return render_template('table.html', data=results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)