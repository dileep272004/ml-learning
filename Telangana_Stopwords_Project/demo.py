from telstop import remove_stopwords, is_stopword, safe_pow

text = "రా నువ్వు హైదరాబాద్ వెళ్లు"

print("Original Text :", text)
print("Cleaned Text  :", remove_stopwords(text))
print("Is 'రా' a stopword? :", is_stopword("రా"))
print("safe_pow(0, 0) =", safe_pow(0, 0))
print("safe_pow(2, 3) =", safe_pow(2, 3))