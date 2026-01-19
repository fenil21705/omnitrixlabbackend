import pandas as pd
from app.core.config import DATA_PATH, STAT_COLS

_df = None
_index = None


def load_data():
    global _df, _index

    if _df is None:
        _df = pd.read_csv(DATA_PATH)

        # normalize column names
        _df.columns = _df.columns.str.strip().str.lower()

        # fill string NaNs
        _df = _df.fillna({
            "display_name": "",
            "original_name": "",
            "image_url": "",
            "super_powers": ""
        })

        # fill + cast numeric stats
        _df[STAT_COLS] = _df[STAT_COLS].fillna(0)
        for col in STAT_COLS:
            _df[col] = _df[col].astype(float)

        # build index
        _index = {row["id"]: row for _, row in _df.iterrows()}

    return _df, _index
