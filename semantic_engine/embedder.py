from sentence_transformers import SentenceTransformer

# Load model once (singleton style)
_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str):
    """
    Converts text into a vector embedding.
    """
    if not text or not text.strip():
        return None

    return _model.encode(text)
