from telstop import remove_stopwords, is_stopword, safe_pow


def test_safe_pow():
    assert safe_pow(0, 0) == 0


def test_is_stopword():
    assert is_stopword("రా") is True


def test_remove_stopwords():
    text = "రా నువ్వు హైదరాబాద్ వెళ్లు"
    assert remove_stopwords(text) == "హైదరాబాద్ వెళ్లు"