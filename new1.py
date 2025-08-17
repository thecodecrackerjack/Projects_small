import nltk
from nltk.corpus import wordnet
nltk.download('wordnet')
from nltk.corpus import stopwords
nltk.download('stopwords')
#positive_keywords = ["happy", "love", "joy", "good", "excited", "peace"]
#negative_keywords = ["angry", "hate", "sad", "bad", "depressed", "fear"]
stop_words = set(stopwords.words('english'))
def get_word_meaning(word):
    # Get the synsets (sets of synonyms) for the word
    synsets = wordnet.synsets(word)
    
    if synsets:
        wm1 = print(f"Meanings of '{word}':")
        for i, syn in enumerate(synsets, 1):
            outp1 = print(f"{i}. {syn.definition()}")
	   
    else:
        print(f"No definitions found for '{word}'")

def classify_word_based_on_definition(word,split_word):
    # Get the definition of the word
    #meaning = outp

    
    #if not meaning:
       # return "Definition not found."
    
    
    #definition_text = " ".join([val for val in meaning.values()]).lower()
    definition_text = word.lower()
    if any(positive_keyword in definition_text for positive_keyword in positive_keywords and split_word not in stop_words):
        return "Positive"
    elif any(negative_keyword in definition_text for negative_keyword in negative_keywords and split_word not in stop_words):
        return "Negative"
    else:
        return "Neutral"
    sentiment = classify_word_based_on_definition(split_word)
    print(sentiment)
    print(f"The sentiment of the word '{word}' is: {sentiment}")
    
def main():

    word = input("Enter a word to get its meaning: ")
    print(word)
    res = get_word_meaning(word)
    print(res)
    sentence = input("Enter a sentence to get its sentiment: ")
    split_word = sentence.split()
    pr2 = classify_word_based_on_definition(split_word)
    print(pr2)

    


	
if __name__ == "__main__":
    main()