import os
import hashlib
import anthropic
import numpy as np
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def get_embedding(text: str) -> list[float]:
    """
    Generate a semantic embedding vector using Claude.
    We ask Claude to score the text on 48 semantic dimensions,
    producing a meaningful vector for similarity search.
    """
    dimensions = [
        "energy", "sadness", "happiness", "anger", "fear", "romantic",
        "danceable", "acoustic", "electronic", "orchestral", "vocal_intensity",
        "tempo_fast", "tempo_slow", "bass_heavy", "melodic", "rhythmic",
        "nostalgic", "futuristic", "dark", "uplifting", "aggressive", "calm",
        "complex", "minimalist", "pop", "rock", "hip_hop", "electronic_genre",
        "soul_rnb", "country", "latin", "classical", "jazz", "folk",
        "party", "introspective", "rebellious", "spiritual", "political",
        "love_theme", "heartbreak", "empowerment", "escapism", "storytelling",
        "experimental", "mainstream", "underground", "timeless"
    ]

    prompt = (
        f"Rate this music description on each dimension from 0.0 to 1.0.\n"
        f"Music: {text}\n\n"
        f"Dimensions: {', '.join(dimensions)}\n\n"
        f"Reply ONLY with {len(dimensions)} numbers separated by commas, in the same order. No labels, no explanation."
    )

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text.strip()
    values = []
    for x in raw.split(","):
        x = x.strip()
        if x:
            try:
                values.append(float(x))
            except ValueError:
                values.append(0.5)

    if len(values) != len(dimensions):
        # fallback: pad or truncate
        values = (values + [0.5] * len(dimensions))[:len(dimensions)]

    return values


def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:
    """Calculate cosine similarity between two vectors."""
    a = np.array(vec1)
    b = np.array(vec2)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return float(np.dot(a, b) / (norm_a * norm_b))