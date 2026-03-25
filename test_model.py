import pickle

model = pickle.load(open('AI task optimizer/model/mood_model.pkl', 'rb'))
vectorizer = pickle.load(open('AI task optimizer/model/vectorizer.pkl', 'rb'))

test_texts = ['sad', 'I feel sad', 'I am sad today', 'happy', 'I am happy', 'I am angry', 'stressed', 'relaxed']
print("Testing improved model:\n")
for text in test_texts:
    vec = vectorizer.transform([text])
    emotion = model.predict(vec)[0]
    print(f'Text: "{text}" -> {emotion}')
