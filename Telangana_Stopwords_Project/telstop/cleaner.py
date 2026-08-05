from .loader import load_stopwords


def remove_stopwords(text, filename="telangana.txt"):
    """
    Remove stopwords from the given text.
    """
    stopwords = load_stopwords(filename)
    words = text.split()
    cleaned = [word for word in words if word not in stopwords]
    return " ".join(cleaned)


def is_stopword(word, filename="telangana.txt"):
    """
    Check whether a word is a stopword.
    """
    stopwords = load_stopwords(filename)
    return word in stopwords