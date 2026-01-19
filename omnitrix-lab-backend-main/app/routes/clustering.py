from fastapi import APIRouter, Query, HTTPException
from app.core.data_loader import load_data
from app.services.clustering_service import run_kmeans

router = APIRouter(prefix="/cluster", tags=["Clustering"])


@router.get("/")
def cluster_aliens(
    algorithm: str = Query("kmeans"),
    k: int = Query(3, ge=2, le=10),
    features: str = Query(
        "strength,speed,intelligence,durability,power,combat"
    )
):
    if algorithm != "kmeans":
        raise HTTPException(
            status_code=400,
            detail="Only K-Means is supported currently"
        )

    df, _ = load_data()

    feature_list = [f.strip() for f in features.split(",") if f.strip()]
    if len(feature_list) < 2:
        raise HTTPException(
            status_code=400,
            detail="At least 2 features are required for clustering"
        )

    try:
        return run_kmeans(
            df=df,
            features=feature_list,
            k=k
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
