import re
from collections import Counter
def preprocess_text(text):
    try:
        # Handle None or invalid input
        if text is None:
            return [], ""

        # Convert to string (safety)
        text = str(text)

        # Empty or whitespace
        if text.strip() == "":
            return [], ""

        # Lowercase
        text = text.lower()

        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)

        # Remove emails
        text = re.sub(r'\S+@\S+', '', text)

        # Remove numbers
        text = re.sub(r'\d+', '', text)

        # Remove special characters / emojis
        text = re.sub(r'[^\w\s]', '', text)

        # Handle repeated characters
        text = re.sub(r'(.)\1{2,}', r'\1', text)

        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text).strip()

        # If nothing left after cleaning
        if text == "":
            return [], ""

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
        print("Error occurred:", e)
        return [], ""
if __name__ == "_main_":
    test_cases = [
        "",                 # Empty string
        "     ",            # Only spaces
        "😍😍😍",            # Only emojis
        "123456789",        # Only numbers
        None,               # None input
        "@@@###$$$",        # Only symbols
        "No!!!",            # Edge meaningful word
    ]
    print("\n--- Error Handling Test Cases ---")
    for i, case in enumerate(test_cases):
        tokens, clean = preprocess_text(case)
        print(f"\nTest Case {i+1}: {case}")
        print("Tokens:", tokens)
        print("Clean Sentence:", clean)