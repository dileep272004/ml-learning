import os


def load_stopwords(filename="telangana.txt"):
    """
    Load stopwords from a text file.
    """

    folder = os.path.join(os.path.dirname(__file__), "stopwords")
    filepath = os.path.join(folder, filename)

    with open(filepath, "r", encoding="utf-8") as file:
        stopwords = set(word.strip() for word in file if word.strip())

    return stopwords