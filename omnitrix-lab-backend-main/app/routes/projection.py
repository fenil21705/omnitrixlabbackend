from fastapi import APIRouter
from app.services.projection_service import project_2d

router = APIRouter(prefix="/projection", tags=["Projection"])

@router.get("/2d")
def projection_2d(
    features: str = "strength,speed,intelligence,durability"
):
    feature_list = features.split(",")

    return {
        "method": "PCA",
        "features": feature_list,
        "points": project_2d(feature_list)
    }
