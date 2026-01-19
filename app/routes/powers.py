from fastapi import APIRouter
from app.core.data_loader import load_data

router = APIRouter(prefix="/powers", tags=["Powers"])

@router.get("")
def all_powers():
    data_list, _ = load_data()
    powers = set()

    for row in data_list:
        p_str = row.get("super_powers", "")
        # The data loader ensures it's a string, assuming the CSV logic holds.
        if p_str:
            for power in p_str.split("|"):
                if power.strip():
                    powers.add(power.strip())

    return sorted(list(powers))
