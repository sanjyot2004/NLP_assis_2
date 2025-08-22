from collections import Counter

# Sample dataset
documents = [
    "Machine learning is fun",
    "Python makes machine learning easy",
    "Bag of words is a simple technique"
]

# Step 1: Tokenize documents
tokenized_docs = [doc.lower().split() for doc in documents]

# Step 2: Build vocabulary
vocab = sorted(set(word for doc in tokenized_docs for word in doc))

# Step 3: Encode each document as BoW vector
bow_matrix = []
for doc in tokenized_docs:
    word_counts = Counter(doc)
    bow_matrix.append([word_counts.get(word, 0) for word in vocab])

# Print results
print("Vocabulary:", vocab)
print("Bag of Words Matrix:")
for row in bow_matrix:
    print(row)
