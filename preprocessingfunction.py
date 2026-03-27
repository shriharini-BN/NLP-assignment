import re

def preprocess_text(text):
    try:
        if not text or text.strip() == "":
            return [], ""
        # Lowercase
        text = text.lower()
        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)
        # Remove emails
        text = re.sub(r'\S+@\S+', '', text)
        # Remove numbers
        text = re.sub(r'\d+', '', text)
        # Remove emojis (basic)
        text = re.sub(r'[^\w\s]', '', text)
        # Handle repeated characters (soooo → soo → so)
        text = re.sub(r'(.)\1{2,}', r'\1', text) 
     # Remove extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        # Tokenize
        tokens = text.split()
        # Remove short words (<=2) except "no", "not"
        filtered_tokens = []
        for word in tokens:
            if len(word) > 2 or word in ["no", "not"]:
                filtered_tokens.append(word)
        clean_sentence = " ".join(filtered_tokens)
        return filtered_tokens, clean_sentence
    except Exception as e:
        return [], ""