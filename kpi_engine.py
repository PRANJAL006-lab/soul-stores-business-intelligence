import pandas as pd
def executive_kpis(df,previous,ads,start=None,end=None):
 revenue=float(df.net_sales.sum()); orders=int(df.orders.sum()); units=int(df.units.sum()); a=ads.copy(); a["date"]=pd.to_datetime(a.date)
 if start: a=a[a.date>=pd.to_datetime(start)]
 if end: a=a[a.date<=pd.to_datetime(end)]
 spend=float(a.spend.sum()); old=float(previous.net_sales.sum()) if not previous.empty else None
 change=f"{(revenue-old)/old*100:+.1f}%" if old else None
 return [{"label":"Net Revenue","value":f"₹{revenue:,.0f}","change":change,"definition":"Sum of daily net sales."},{"label":"Orders","value":f"{orders:,}","definition":"Orders in selected period."},{"label":"Average Order Value","value":f"₹{revenue/orders:,.0f}" if orders else "N/A","definition":"Net revenue divided by orders."},{"label":"Units Sold","value":f"{units:,}","definition":"Units sold."},{"label":"Paid Media Spend","value":f"₹{spend:,.0f}","definition":"Paid media spend in selected period."},{"label":"Blended MER","value":f"{revenue/spend:.2f}x" if spend else "N/A","definition":"Business net sales divided by paid media spend; not platform ROAS."}]
def channel_summary(df): return df.groupby("channel",as_index=False).agg(net_sales=("net_sales","sum"),orders=("orders","sum"),units=("units","sum"))
def marketing_summary(ads,start,end):
 d=ads.copy(); d["date"]=pd.to_datetime(d.date)
 if start: d=d[d.date>=pd.to_datetime(start)]
 if end: d=d[d.date<=pd.to_datetime(end)]
 return d.groupby("platform",as_index=False).agg(spend=("spend","sum"),attributed_revenue=("attributed_revenue","sum"),clicks=("clicks","sum"),impressions=("impressions","sum"),conversions=("conversions","sum"))
def website_summary(df,start,end):
 d=df.copy()
 if not d.empty:
  d["month"]=pd.to_datetime(d.month)
  if start: d=d[d.month>=pd.to_datetime(start)]
  if end: d=d[d.month<=pd.to_datetime(end)]
 return d
def inventory_summary(df): return df.copy()
