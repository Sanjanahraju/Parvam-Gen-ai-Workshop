import re
from collections import Counter
from typing import List

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "he", "in", "is", "it", "its", "of", "on", "that", "the",
    "to", "was", "were", "will", "with", "this", "these", "those",
    "they", "their", "them", "but", "or", "if", "then", "so", "because",
    "than", "too", "very", "can", "could", "should", "would", "may",
    "might", "we", "you", "your", "I", "me", "my", "our", "us"
}


def tokenize(text: str) -> List[str]:
    """Return a list of lowercase words from text."""
    return re.findall(r"\b[a-zA-Z']+\b", text.lower())


def split_sentences(text: str) -> List[str]:
    """Split text into sentences using simple punctuation boundaries."""
    text = text.strip()
    if not text:
        return []
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def build_keyword_frequency(text: str) -> Counter[str]:
    """Build keyword frequency ignoring common stopwords."""
    words = [word for word in tokenize(text) if word not in STOPWORDS]
    return Counter(words)


def score_sentence(sentence: str, frequencies: Counter[str]) -> int:
    """Score a sentence by summing keyword frequencies."""
    return sum(frequencies[word] for word in tokenize(sentence))


def summarize(text: str) -> str:
    """Return the most important sentence based on keyword frequency."""
    sentences = split_sentences(text)
    if not sentences:
        return ""
    if len(sentences) == 1:
        return sentences[0]

    frequencies = build_keyword_frequency(text)
    best_sentence = max(sentences, key=lambda sentence: score_sentence(sentence, frequencies))
    return best_sentence.strip()


if __name__ == "__main__":
    example_text = (
        "Natural language processing is a field of artificial intelligence. "
        "It helps computers understand and generate human language. "
        "Keyword frequency analysis is a simple technique for summarization. "
        "The best sentence is chosen based on how important its words are."
    )
    summary = summarize(example_text)
    print("Original text:\n", example_text)
    print("\nSummary:\n", summary)
