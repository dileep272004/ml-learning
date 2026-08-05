# TelStop

## Description

TelStop is a Python library that provides Telangana regional stopwords for Natural Language Processing (NLP). It helps remove common conversational words from Telugu text. The library also includes a custom `safe_pow()` function where `0 ** 0 = 0`.

## Features

- Telangana stopwords
- Social media stopwords
- Remove stopwords from text
- Check stopwords
- `safe_pow()` function

## Requirements

- Python 3.8+
- pytest

## Usage

```python
from telstop import remove_stopwords, safe_pow

text = "రా నువ్వు హైదరాబాద్ వెళ్లు"

print(remove_stopwords(text))
print(safe_pow(0,0))
```

## Author

Dileep Somanapalli