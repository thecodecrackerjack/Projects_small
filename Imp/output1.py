import dictonary_words
from dictonary_word import get_word_meaning



wrdp = input("Enter a word to get its meaning: ")
print (wrdp)
outp = get_word_meaning(wrdp)
print(outp)



positive_keywords = ["happy", "love", "joy", "good", "excited", "peace"]
negative_keywords = ["angry", "hate", "sad", "bad", "depressed", "fear"]

def classify_word_based_on_definition(outp):
    # Get the definition of the word
    meaning = outp

    
    if not meaning:
        return "Definition not found."
    
    # Check the definition for sentiment-related keywords
    definition_text = " ".join([val for val in meaning.values()]).lower()
    
    if any(positive_keyword in definition_text for positive_keyword in positive_keywords):
        return "Positive"
    elif any(negative_keyword in definition_text for negative_keyword in negative_keywords):
        return "Negative"
    else:
        return "Neutral"

# Example usage
word1 = input("Enter a word: ")
sentiment = classify_word_based_on_definition(outp)
print(f"The sentiment of the word '{outp}' is: {sentiment}")