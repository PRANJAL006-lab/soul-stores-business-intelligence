from pathlib import Path
import os
APP_TITLE="Soul Stores | Executive BI"
BASE_DIR=Path(__file__).resolve().parent
WORKBOOK_PATH=Path(os.getenv("SOUL_STORES_WORKBOOK",BASE_DIR/"data/source/Soul_Stores_Technical_BI_Report_Specifications_and_Simulated_Data.xlsx"))
DATA_MODE=os.getenv("SOUL_STORES_DATA_MODE","sample").lower()
DEMO_BANNER="DEMO ENVIRONMENT — SIMULATED DATA — NOT ACTUAL BUSINESS RESULTS"
DEFAULT_FY_START="2025-04-01"
DEFAULT_FY_END="2026-03-31"
CURRENCY="₹"
TIMEZONE="Asia/Kolkata"
