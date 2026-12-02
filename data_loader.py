import pandas as pd
from config import DATA_MODE,WORKBOOK_PATH
from core.sample_data import build_sample_bundle

SHEETS={"Daily Sales":{"date","channel","net_sales","orders","units"},"Ads Daily":{"date","platform","spend","attributed_revenue","clicks","impressions","conversions"},"Brand Sales":{"brand","net_sales","units","orders"},"Category Sales":{"category","net_sales","units"},"Website Funnel":{"month","sessions","product_views","add_to_cart","purchases"},"Inventory Size":{"category","size","units_sold","closing_stock"}}

def load_data_bundle():
 if DATA_MODE=="sample": return {**build_sample_bundle(),"source_status":"SIMULATED SAMPLE DATA"}
 if DATA_MODE!="import": raise ValueError("SOUL_STORES_DATA_MODE must be sample or import")
 if not WORKBOOK_PATH.exists(): raise FileNotFoundError(f"Workbook not found: {WORKBOOK_PATH}")
 xls=pd.ExcelFile(WORKBOOK_PATH); out={}
 for sheet,required in SHEETS.items():
  if sheet not in xls.sheet_names: raise ValueError(f"Missing workbook sheet: {sheet}")
  df=pd.read_excel(WORKBOOK_PATH,sheet_name=sheet); df.columns=[str(c).strip().lower().replace(" ","_") for c in df.columns]
  missing=required-set(df.columns)
  if missing: raise ValueError(f"{sheet} missing columns: {', '.join(sorted(missing))}")
  out[sheet]=df
 for key,col in [("Daily Sales","date"),("Ads Daily","date"),("Website Funnel","month")]:
  out[key][col]=pd.to_datetime(out[key][col])
 return {"daily_sales":out["Daily Sales"],"ads_daily":out["Ads Daily"],"brand_sales":out["Brand Sales"],"category_sales":out["Category Sales"],"website_funnel":out["Website Funnel"],"customer_segments":pd.DataFrame(),"inventory_size":out["Inventory Size"],"source_status":f"Imported: {WORKBOOK_PATH.name}"}
