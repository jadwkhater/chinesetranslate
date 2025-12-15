from flask import Flask, request, render_template
import jieba
import pinyin
from deep_translator import GoogleTranslator

app = Flask(__name__, template_folder='../templates')

# Initialize translator once to save time
translator = GoogleTranslator(source='zh-CN', target='en')

@app.route('/', methods=['GET', 'POST'])
def home():
    # If the request is GET (browser visit), show the test form
    if request.method == 'GET':
        return render_template('table.html', data=None)

    # If POST, we process the text
    # Support both JSON (from iPhone) and Form Data (from browser testing)
    if request.is_json:
        raw_text = request.json.get('text', '')
    else:
        raw_text = request.form.get('text', '')

    if not raw_text:
        return "No text provided", 400

    # 1. Segment text (Split "我爱学习" -> ["我", "爱", "学习"])
    seg_list = jieba.cut(raw_text, cut_all=False)
    
    # 2. Build the data rows
    results = []
    
    # We collect words first to avoid making 100 API calls if possible,
    # but for simplicity/accuracy in this MVP, we loop.
    for word in seg_list:
        if word.strip() and word not in ["，", "。", "！", "？", "：", "\n", "\r"]:
            
            # Get Pinyin
            py = pinyin.get(word)
            
            # Get Definition (Translate the word)
            # Note: Translating single words can be tricky, but this is the easiest "no-database" method.
            try:
                definition = translator.translate(word)
            except:
                definition = "..."

            results.append({
                "hanzi": word,
                "pinyin": py,
                "def": definition
            })

    # 3. Return the rendered HTML table
    return render_template('table.html', data=results)

# This is for running locally
if __name__ == '__main__':
    app.run(debug=True, port=5000)