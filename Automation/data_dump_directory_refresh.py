import os
from dotenv import load_dotenv
import pandas as pd
from pathlib import Path


load_dotenv()
ticker_tracker = os.environ.get("TICKER_TRACKER")
storage = os.environ.get("DD_TICKER")

df0 = pd.read_excel(ticker_tracker, sheet_name="TICKER")
tickers = df0["Ticker"].tolist()

for item in tickers:
    dir_path = Path(os.path.join(storage, item.upper()))

    if os.path.isdir(dir_path):
        print(f'\u0023\u2757  \u2705 Directory {item.upper()} Exists')
    else:
        os.makedirs(dir_path, exist_ok=True)
        print(f'\u0023\u2757 Making Directory {item.upper()}')

    