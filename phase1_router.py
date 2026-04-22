import numpy as np

# Improved keyword-based embedding
def get_embedding(text):
    text = text.lower()

    features = [
        text.count("ai"),
        text.count("crypto"),
        text.count("market"),
        text.count("finance"),
        text.count("privacy"),
        text.count("nature"),
        text.count("tech"),
        text.count("money"),
        text.count("developer"),
        text.count("job")
    ]

    return np.array(features)


# Cosine similarity
def cosine_similarity(a, b):
    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# Personas
personas = {
    "bot_a": "AI crypto Elon Musk space technology developers",
    "bot_b": "privacy nature anti-tech capitalism society",
    "bot_c": "markets finance trading ROI money investment"
}


# Precompute embeddings
persona_embeddings = {
    bot: get_embedding(text)
    for bot, text in personas.items()
}


def route_post_to_bots(post_content, threshold=0.3):
    post_emb = get_embedding(post_content)

    matched = []
    for bot, emb in persona_embeddings.items():
        sim = cosine_similarity(post_emb, emb)

        print(f"{bot} similarity: {sim:.2f}")  # for debugging

        if sim > threshold:
            matched.append(bot)

    return matched


# Test
if __name__ == "__main__":
    post = "OpenAI released a new AI model replacing developers"

    print("\nMatched Bots:", route_post_to_bots(post))