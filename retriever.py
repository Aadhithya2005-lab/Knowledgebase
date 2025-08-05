from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def get_best_match(user_input: str, text: str, top_k: int = 1):
    chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]
    embeddings = model.encode(chunks, convert_to_tensor=True)
    user_embedding = model.encode(user_input, convert_to_tensor=True)
    scores = util.cos_sim(user_embedding, embeddings)[0]
    best_indices = scores.topk(top_k).indices.tolist()
    return [chunks[i] for i in best_indices]
