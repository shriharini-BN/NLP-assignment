from collections import Counter

all_tokens = []

for s in sentences:
    tokens, _ = preprocess_text(s)
    all_tokens.extend(tokens)

counter = Counter(all_tokens)

print("\nTop 10 frequent:", counter.most_common(10))

least = sorted(counter.items(), key=lambda x: x[1])[:5]
print("Least frequent:", least)