import numpy as np
import pandas as pd

def build_sample_bundle():
 rng=np.random.default_rng(42); dates=pd.date_range("2025-04-01","2026-03-31",freq="D")
 rows=[]
 for d in dates:
  for channel,w in zip(["Website","Offline Retail","Instagram","WhatsApp"],[.52,.28,.12,.08]):
   orders=max(1,int(rng.poisson(42*w))); rows.append([d,channel,round(orders*rng.normal(2850,350),2),orders,int(orders*rng.uniform(1.1,1.8))])
 sales=pd.DataFrame(rows,columns=["date","channel","net_sales","orders","units"])
 ads=[]
 for d in dates:
  for platform,sp,roas in [("Meta",15500,3.1),("Google",10500,4.0)]:
   spend=max(1000,rng.normal(sp,sp*.12)); imp=int(spend*rng.uniform(8,13)); clicks=int(imp*rng.uniform(.012,.035)); conv=max(1,int(clicks*rng.uniform(.015,.045)))
   ads.append([d,platform,round(spend,2),round(spend*rng.normal(roas,.4),2),clicks,imp,conv])
 ads=pd.DataFrame(ads,columns=["date","platform","spend","attributed_revenue","clicks","impressions","conversions"])
 brands=pd.DataFrame([["Levi's",12500000,4700,3200,.46],["BrandHills",8200000,3500,2400,.43],["Saideep",6700000,2800,1900,.41]],columns=["brand","net_sales","units","orders","gross_margin"])
 cats=pd.DataFrame([["Denim",10500000,4200],["Casual Wear",8300000,3600],["Footwear",5400000,1800],["Accessories",3800000,2200]],columns=["category","net_sales","units"])
 web=pd.DataFrame([["2025-04-01",125000,26000,14800,4200],["2025-07-01",139000,29100,16300,4650],["2025-10-01",158000,34200,19200,5700],["2026-01-01",171000,37100,21000,6300]],columns=["month","sessions","product_views","add_to_cart","purchases"]); web["month"]=pd.to_datetime(web.month)
 inv=pd.DataFrame([["Denim","28",420,90],["Denim","30",610,75],["Denim","32",730,60],["Casual Wear","M",520,95],["Casual Wear","L",490,70]],columns=["category","size","units_sold","closing_stock"])
 return {"daily_sales":sales,"ads_daily":ads,"brand_sales":brands,"category_sales":cats,"website_funnel":web,"customer_segments":pd.DataFrame(),"inventory_size":inv}
