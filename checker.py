
import re
from config import (
    STOPWORDS,
    SUPPORTED_THRESHOLD,
    PARTIAL_THRESHOLD
)

def split_into_claims(answer):
    """Split an answer into individual claims."""
    claims = re.split(r'(?<=[.!?])\s+', answer.strip())
    return [claim.strip() for claim in claims if claim.strip()]






def normalize(text):
    """Convert text into meaningful words."""
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)

    words = set(text.split())

    return words - STOPWORDS




def check_claim(reference, claim):
    """Compare a claim against individual reference sentences."""

    reference_sentences = split_into_claims(reference)
    claim_words = normalize(claim)

    if not claim_words:
        return "unsupported"

    best_similarity = 0

    for sentence in reference_sentences:
        reference_words = normalize(sentence)

        if not reference_words:
            continue

        overlap = len(claim_words & reference_words)
        similarity = overlap / len(claim_words)

        best_similarity = max(best_similarity, similarity)

    if best_similarity >= SUPPORTED_THRESHOLD:
        return "supported"

    elif best_similarity >= PARTIAL_THRESHOLD:
        return "partially_supported"

    return "unsupported"





def check_answer(reference, answer):
    """Check every claim in an AI-generated answer."""
    claims = split_into_claims(answer)

    results = []

    for claim in claims:
        verdict = check_claim(reference, claim)

        results.append({
            "claim": claim,
            "verdict": verdict
        })

    return results
