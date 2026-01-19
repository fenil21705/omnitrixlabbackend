from fastapi import APIRouter, HTTPException
from app.core.data_loader import load_data

router = APIRouter(prefix="/aliens", tags=["Aliens"])


@router.get("")
def list_aliens():
    df, _ = load_data()
    return (
        df[
            [
                "id",
                "display_name",
                "original_name",
                "image_url",
                "strength",
                "speed",
                "intelligence",
                "durability",
                "power",
                "combat",
            ]
        ]
        .rename(columns={"display_name": "name"})
        .fillna("")          # 🔥 critical
        .to_dict(orient="records")
    )



@router.get("/{alien_id}")
def alien_detail(alien_id: str):
    _, index = load_data()
    alien = index.get(alien_id)

    if alien is None:
        raise HTTPException(status_code=404, detail="Alien not found")

    return {
        "id": alien["id"],
        "name": alien["display_name"],
        "original_name": alien["original_name"],
        "image_url": alien["image_url"],
        "stats": {
            "intelligence": alien["intelligence"],
            "strength": alien["strength"],
            "speed": alien["speed"],
            "durability": alien["durability"],
            "power": alien["power"],
            "combat": alien["combat"],
        },
        "super_powers": (
            alien["super_powers"].split("|")
            if isinstance(alien["super_powers"], str)
            else []
        ),
    }
