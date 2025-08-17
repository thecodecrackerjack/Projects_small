from transformers import pipeline

# Load the pre-trained emotion detection model from Hugging Face
emotion_detector = pipeline("text-classification", model="j-hartmann/emotion-english-distilbert")

# Function to detect emotion in a text
def detect_emotion(text):
    result = emotion_detector(text)
    emotion = result[0]['label']
    confidence = result[0]['score']
    return emotion, confidence

# Example usage
if __name__ == "__main__":
    text = input("Enter text to analyze emotion: ")
    emotion, confidence = detect_emotion(text)
    print(f"Detected Emotion: {emotion} with confidence: {confidence:.2f}")
