from fastapi import APIRouter
from app.core.data_loader import load_data

router = APIRouter(prefix="/powers", tags=["Powers"])

@router.get("")
def all_powers():
    df, _ = load_data()
    powers = set()

    for p in df["super_powers"]:
        for power in p.split("|"):
            if power:
                powers.add(power)

    return sorted(powers)
