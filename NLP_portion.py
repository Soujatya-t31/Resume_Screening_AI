from nltk.tokenize import word_tokenize 
from nltk.corpus import stopwords

def nlp_func(text):
    text = text.lower()
    text = word_tokenize(text)

    stop_words = set(stopwords.words("english"))
    text = [w for w in text if w not in stop_words]

    return text

    