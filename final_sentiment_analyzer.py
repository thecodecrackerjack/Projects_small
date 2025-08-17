from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.corpus import stopwords
import nltk
nltk.download('vader_lexicon')

nltk.download('stopwords')

sia = SentimentIntensityAnalyzer()
stop_words = set(stopwords.words('english'))

# Analyze sentiment of a word or sentence
sentence = input("enter a sentence:")
words = sentence.split()
print("Words:", words)
for word in words:
	if word not in stop_words:
    		score = sia.polarity_scores(word)
	score.pop('compound', None)
	print(score)
	if score['pos'] != 0.0:
		print("sentiment is Positive")
	elif score['neg'] != 0.0:
		print("sentiment is Negative")
	elif score['neu'] != 0.0:
		print("No sentiment")

                






