import pandas as pd
from pathlib import Path


def save_to_csv(info, filename="price_gold"):
    filepath = Path(__file__).parent / filename
    filepath.parent.mkdir(parents=True, exist_ok=True)

    data = pd.DataFrame([info])
    data.to_csv(
        filepath,
        mode="a",
        header=not filepath.exists(),
        index=False,
        encoding="utf-8",
    )
