import json
import os

class SimpleTranslator:
    def __init__(self):
        self.dictionary = {}
        self.load_dictionary()
    
    def load_dictionary(self):
        if os.path.exists("translations.json"):
            with open("translations.json", "r", encoding="utf-8") as f:
                self.dictionary = json.load(f)
        else:
            self.dictionary = {
                "en": {
                    "es": {"hello": "hola", "goodbye": "adios", "thank you": "gracias"},
                    "fr": {"hello": "bonjour", "goodbye": "au revoir", "thank you": "merci"},
                    "de": {"hello": "hallo", "goodbye": "auf wiedersehen", "thank you": "danke"}
                }
            }
            self.save_dictionary()
    
    def save_dictionary(self):
        with open("translations.json", "w", encoding="utf-8") as f:
            json.dump(self.dictionary, f, indent=2, ensure_ascii=False)
    
    def translate(self, text, source_lang, target_lang):
        text_lower = text.lower()
        
        if source_lang not in self.dictionary:
            return f"Source language '{source_lang}' not supported"
        
        if target_lang not in self.dictionary[source_lang]:
            return f"Translation to '{target_lang}' not available"
        
        translations = self.dictionary[source_lang][target_lang]
        
        if text_lower in translations:
            return translations[text_lower]
        
        return f"No translation found for '{text}'"
    
    def add_translation(self, text, source_lang, target_lang, translation):
        if source_lang not in self.dictionary:
            self.dictionary[source_lang] = {}
        
        if target_lang not in self.dictionary[source_lang]:
            self.dictionary[source_lang][target_lang] = {}
        
        self.dictionary[source_lang][target_lang][text.lower()] = translation
        self.save_dictionary()
        return "Translation added"

def main():
    translator = SimpleTranslator()
    
    print("Simple Language Translator")
    print("=" * 40)
    
    while True:
        print("\nOptions:")
        print("1. Translate text")
        print("2. Add translation")
        print("3. Exit")
        
        choice = input("\nEnter choice: ").strip()
        
        if choice == "1":
            text = input("Enter text to translate: ").strip()
            source = input("Source language (en, es, fr, de): ").strip()
            target = input("Target language (en, es, fr, de): ").strip()
            result = translator.translate(text, source, target)
            print(f"Translation: {result}")
        
        elif choice == "2":
            text = input("Enter text: ").strip()
            source = input("Source language: ").strip()
            target = input("Target language: ").strip()
            translation = input("Enter translation: ").strip()
            result = translator.add_translation(text, source, target, translation)
            print(result)
        
        elif choice == "3":
            break
        
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()

