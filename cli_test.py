import jieba
import pinyin
from deep_translator import GoogleTranslator

def run_terminal_sight():
    # 1. Setup
    translator = GoogleTranslator(source='zh-CN', target='en')
    
    print("\n🇨🇳 --- CHINESE SIGHT TERMINAL --- 🇨🇳")
    print("Type 'exit' to quit.\n")

    while True:
        # 2. Get Input
        text = input("Enter Chinese text: ")
        if text.lower() == 'exit':
            break
            
        print("\nProcessing...")
        
        # 3. Segment (Chop the sentence)
        seg_list = jieba.cut(text, cut_all=False)
        
        # 4. Print Table Header
        # We use f-strings with spacing (e.g., <12) to align columns
        print(f"{'-'*60}")
        print(f"{'WORD':<12} | {'PINYIN':<20} | {'DEFINITION'}")
        print(f"{'-'*60}")

        # 5. Process and Print Rows
        for word in seg_list:
            # Filter out empty spaces and punctuation
            if word.strip() and word not in "，。！？：":
                
                # Get Pinyin
                py = pinyin.get(word)
                
                # Get Definition
                try:
                    defn = translator.translate(word)
                except Exception as e:
                    defn = "..."

                # Print row
                # Note: Chinese characters are 'wide', so alignment might look slightly off 
                # depending on your terminal font, but it will be readable.
                print(f"{word:<12} | {py:<20} | {defn}")
        
        print(f"{'-'*60}\n")

if __name__ == "__main__":
    run_terminal_sight()