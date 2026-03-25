# Test the new speech emotion mapping
def test_speech_emotion_mapping():
    # Direct keyword mapping for speech (same as in app.py)
    speech_emotion_map = {
        'happy': 'Happy', 'excited': 'Happy', 'great': 'Happy', 'good': 'Happy',
        'wonderful': 'Happy', 'fantastic': 'Happy', 'amazing': 'Happy',
        'sad': 'Sad', 'unhappy': 'Sad', 'depressed': 'Sad', 'disappointed': 'Sad',
        'down': 'Sad', 'blue': 'Sad',
        'stressed': 'Stress', 'stress': 'Stress', 'overwhelmed': 'Stress',
        'anxious': 'Stress', 'worried': 'Stress', 'tired': 'Stress', 'exhausted': 'Stress',
        'angry': 'Angry', 'mad': 'Angry', 'furious': 'Angry', 'upset': 'Angry',
        'frustrated': 'Angry', 'annoyed': 'Angry',
        'calm': 'Calm', 'peaceful': 'Calm', 'relaxed': 'Calm', 'serene': 'Calm',
        'content': 'Calm', 'chill': 'Calm'
    }

    test_inputs = [
        'I am happy',
        'I feel sad',
        'I am stressed',
        'I am angry',
        'I feel calm',
        'This is a normal sentence without emotion keywords'
    ]

    print("Testing speech emotion mapping:")
    print("=" * 50)

    for text in test_inputs:
        text_lower = text.lower().strip()
        detected_emotion = None

        # Check for direct emotion keywords
        for keyword, emotion in speech_emotion_map.items():
            if keyword in text_lower:
                detected_emotion = emotion
                confidence = 0.9  # High confidence for direct keyword match
                break

        if detected_emotion:
            print(f'Input: "{text}" -> Direct mapping: {detected_emotion} (confidence: {confidence})')
        else:
            print(f'Input: "{text}" -> No direct mapping found (would use ML model)')

if __name__ == "__main__":
    test_speech_emotion_mapping()