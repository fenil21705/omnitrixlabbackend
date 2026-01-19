from fastapi import APIRouter, Query
from app.core.data_loader import load_data
from app.services.similarity_service import compute_similarity

router = APIRouter(prefix="/similarity", tags=["Similarity"])


@router.get("/")
def get_similarity(
    alien_id: str,
    metric: str = Query("cosine", enum=["cosine", "euclidean", "manhattan"]),
    top_k: int = 3
):
    df, _ = load_data()

    return compute_similarity(
        data_list=df,
        alien_id=alien_id,
        metric=metric,
        top_k=top_k
    )
