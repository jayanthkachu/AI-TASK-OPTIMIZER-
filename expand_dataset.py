import pandas as pd

# Expanded mood dataset with more balanced examples
data = {
    "text": [
        # Happy (15 samples)
        "I feel very happy today",
        "I am excited to work",
        "I am so excited and motivated",
        "I love my job",
        "I'm feeling great",
        "This is wonderful",
        "I'm in a good mood",
        "Everything is amazing",
        "I feel blessed and joyful",
        "I am delighted",
        "I'm thrilled about this",
        "I feel phenomenal",
        "This brings me joy",
        "I'm so happy right now",
        "I feel on top of the world",
        
        # Stress (13 samples)
        "I feel tired and stressed",
        "I feel overwhelmed with tasks",
        "I'm stressed out about deadlines",
        "I have too much work",
        "I'm anxious and worried",
        "I feel the pressure",
        "This is taking a toll on me",
        "I can't cope with this",
        "I'm feeling very tense",
        "I'm worried about the future",
        "This workload is exhausting",
        "I'm panic-stricken",
        "I feel overwhelmed",
        
        # Sad (13 samples)
        "I feel sad today",
        "I'm feeling down",
        "I'm not doing well emotionally",
        "I miss someone",
        "Things aren't going well",
        "I feel disappointed",
        "I'm melancholic",
        "I feel lonely",
        "I'm grieving",
        "I feel hurt and disappointed",
        "I'm sad about this situation",
        "I feel depressed",
        "Everything feels wrong",
        
        # Angry (13 samples)
        "I feel frustrated with work",
        "I am angry about this situation",
        "I'm furious right now",
        "This makes me so mad",
        "I'm irritated and annoyed",
        "I'm furious at this injustice",
        "I feel enraged",
        "This is infuriating",
        "I'm angry at myself",
        "I feel outraged",
        "I'm seething with anger",
        "I feel bitter",
        "This is making me very upset",
        
        # Calm (12 samples)
        "I feel relaxed and calm",
        "I am enjoying my work",
        "I feel peaceful",
        "I'm at ease",
        "Life is serene right now",
        "I feel composed",
        "I'm in a zen state",
        "Everything is tranquil",
        "I feel centered and grounded",
        "I'm content with my life",
        "I feel balanced",
        "I'm satisfied",
    ],
    "emotion": [
        # Happy
        "Happy", "Happy", "Happy", "Happy", "Happy",
        "Happy", "Happy", "Happy", "Happy", "Happy",
        "Happy", "Happy", "Happy", "Happy", "Happy",
        
        # Stress
        "Stress", "Stress", "Stress", "Stress", "Stress",
        "Stress", "Stress", "Stress", "Stress", "Stress",
        "Stress", "Stress", "Stress",
        
        # Sad
        "Sad", "Sad", "Sad", "Sad", "Sad",
        "Sad", "Sad", "Sad", "Sad", "Sad",
        "Sad", "Sad", "Sad",
        
        # Angry
        "Angry", "Angry", "Angry", "Angry", "Angry",
        "Angry", "Angry", "Angry", "Angry", "Angry",
        "Angry", "Angry", "Angry",
        
        # Calm
        "Calm", "Calm", "Calm", "Calm", "Calm",
        "Calm", "Calm", "Calm", "Calm", "Calm",
        "Calm", "Calm",
    ]
}

df = pd.DataFrame(data)
df.to_csv("AI task optimizer/Data/mood_dataset.csv", index=False)
print(f"✓ Dataset created with {len(df)} samples")
print(f"\nEmotion distribution:")
print(df['emotion'].value_counts().sort_index())
