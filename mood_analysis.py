import text2emotion as te

text = "I am so happy today, this is wonderful!"
emotions = te.get_emotion(text)
print(emotions)
text_negative = "I am really angry about this situation, it's terrible."
emotions_negative = te.get_emotion(text_negative)
print(emotions_negative)