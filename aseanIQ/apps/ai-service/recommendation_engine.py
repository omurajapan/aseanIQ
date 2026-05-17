from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("multilingual-e5-large")


def compute_match(project_text, supplier_text):
    project_embedding = model.encode([project_text])
    supplier_embedding = model.encode([supplier_text])

    similarity = cosine_similarity(
        project_embedding,
        supplier_embedding
    )

    return float(similarity[0][0])
