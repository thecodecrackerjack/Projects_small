import nltk
from nltk.corpus import wordnet

# Download wordnet data if not already downloaded
nltk.download('wordnet')

def get_word_meaning(word):
    # Get the synsets (sets of synonyms) for the word
    synsets = wordnet.synsets(word)
    
    if synsets:
        wm = print(f"Meanings of '{word}':")
        for i, syn in enumerate(synsets, 1):
            outp1 = print(f"{i}. {syn.definition()}")
	   
    else:
        print(f"No definitions found for '{word}'")




