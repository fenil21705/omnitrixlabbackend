from fastapi import APIRouter, HTTPException
from app.core.data_loader import load_data

router = APIRouter(prefix="/aliens", tags=["Aliens"])


@router.get("")
def list_aliens():
    data_list, _ = load_data()
    
    # Return subset of fields, 'display_name' -> 'name'
    result = []
    keys_to_keep = [
        "id", "original_name", "image_url",
        "strength", "speed", "intelligence", 
        "durability", "power", "combat"
    ]
    
    for row in data_list:
        alien = {k: row.get(k) for k in keys_to_keep}
        alien["name"] = row.get("display_name", "")
        result.append(alien)
        
    return result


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
            "intelligence": float(alien.get("intelligence", 0)),
            "strength": float(alien.get("strength", 0)),
            "speed": float(alien.get("speed", 0)),
            "durability": float(alien.get("durability", 0)),
            "power": float(alien.get("power", 0)),
            "combat": float(alien.get("combat", 0)),
        },
        "super_powers": (
            alien["super_powers"].split("|")
            if alien.get("super_powers")
            else []
        ),
    }
