from flask import Flask, request, render_template
import jieba
import pinyin
from deep_translator import GoogleTranslator
import re

app = Flask(__name__, template_folder='../templates')
translator = GoogleTranslator(source='zh-CN', target='en')

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'GET':
        return render_template('table.html', data=None)

    if request.is_json:
        raw_text = request.json.get('text', '')
    else:
        raw_text = request.form.get('text', '')

    if not raw_text:
        return "No text provided", 400

    # --- STEP 1: LINE FILTERING ---
    # Split text into lines (to handle screenshot formatting)
    lines = raw_text.splitlines()
    
    # Only keep lines that contain at least one Chinese character
    # This removes "Settings", "12:00 PM", "Back", etc.
    valid_lines = [line for line in lines if re.search(r'[\u4e00-\u9fff]', line)]
    
    # Join them back together to process the flow
    cleaned_text = "\n".join(valid_lines)

    # --- STEP 2: SEGMENTATION ---
    seg_list = jieba.cut(cleaned_text, cut_all=False)
    
    results = []
    
    # Define punctuation to ignore (both Chinese and English)
    ignore_chars = {"，", "。", "！", "？", "：", " ", "\n", "\r", ",", ".", "!", "?", ":"}

    for word in seg_list:
        word = word.strip()
        
        # If word is empty or just punctuation, skip it
        if not word or word in ignore_chars:
            continue

        # --- STEP 3: CONTEXTUAL PROCESSING ---
        # Check if the specific word is Chinese
        if re.search(r'[\u4e00-\u9fff]', word):
            # Case A: Chinese Word -> Get Pinyin & Translate
            py = pinyin.get(word)
            try:
                definition = translator.translate(word)
            except:
                definition = "..."
        else:
            # Case B: English/Number (inside a valid line) -> Keep as is
            py = ""      # No Pinyin needed for English
            definition = "" # No definition needed (it's already English)

        results.append({
            "hanzi": word,
            "pinyin": py,
            "def": definition
        })

    return render_template('table.html', data=results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)