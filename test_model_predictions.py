import pickle

# Load model and vectorizer
model = pickle.load(open('AI task optimizer/model/mood_model.pkl', 'rb'))
vectorizer = pickle.load(open('AI task optimizer/model/vectorizer.pkl', 'rb'))

# Test different inputs
test_texts = [
    'happy',
    'I am happy',
    'I feel happy',
    'I am feeling happy',
    'sad',
    'I am sad',
    'I feel sad',
    'stressed',
    'I am stressed',
    'I feel stressed',
    'angry',
    'I am angry',
    'calm',
    'I am calm',
    'I feel calm'
]

print("Testing model predictions:")
print("=" * 50)

for text in test_texts:
    text_vec = vectorizer.transform([text])
    prediction = model.predict(text_vec)[0]
    probabilities = model.predict_proba(text_vec)[0]
    confidence = max(probabilities)
    print(f'Text: "{text}" -> Predicted: {prediction} (confidence: {confidence:.2f})')

print("\nModel classes:", model.classes_)