import sys
from pathlib import Path
from core.scraper.scraper_multi import GoldServise
from core.storage.storage_csv import save_to_csv
from core.storage.storage_database import save_to_db


sys.path.append(str(Path(__file__).resolve().parent.parent))

"step one: give information"
scraper = GoldServise()
info = scraper.get_information()

"step two save to csv file"
filepath = Path(__file__).resolve().parent.parent / "price.csv"
save_to_csv(info, filepath)

"step tree save to database"
save_to_db(info)
