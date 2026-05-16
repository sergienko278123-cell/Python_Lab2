from googletrans import Translator, LANGUAGES

def CodeLang(lang: str) -> str:
    """Повертає код мови за назвою або назву за кодом."""
    lang = lang.lower().strip()
    
    # Якщо це код (наприклад, 'en'), повертаємо назву ('english')
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    
    # Якщо це назва (наприклад, 'english'), повертаємо код ('en')
    for code, name in LANGUAGES.items():
        if name == lang:
            return code
            
    return "Error: Language not found"

def LangDetect(txt: str) -> str:
    """Визначає мову тексту та впевненість (confidence)."""
    translator = Translator()
    try:
        result = translator.detect(txt)
        return f"Detected(lang={result.lang}, confidence={result.confidence})"
    except Exception as e:
        return f"Error: {str(e)}"

def TransLate(str_txt: str, lang: str) -> str:
    """Перекладає текст на задану мову."""
    translator = Translator()
    
    # Приводимо назву мови до коду, якщо передано назву
    dest_code = lang.lower()
    if dest_code not in LANGUAGES:
        dest_code = CodeLang(lang)
    
    if "Error" in dest_code:
        return "Error: Invalid destination language"

    try:
        translated = translator.translate(str_txt, dest=dest_code)
        return translated.text
    except Exception as e:
        return f"Error during translation: {str(e)}"

# --- Демонстрація виконання (згідно з прикладом у завданні) ---
if __name__ == "__main__":
    txt = "Доброго дня. Як справи?"
    lang = "en"
    
    print(txt)
    print(LangDetect(txt))
    print(TransLate(txt, lang))
    print(CodeLang("En"))
    print(CodeLang("English"))