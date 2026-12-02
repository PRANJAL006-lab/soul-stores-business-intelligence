import pandas as pd
def filter_sales(df,start,end,channels=None):
 out=df.copy(); out["date"]=pd.to_datetime(out.date)
 if start: out=out[out.date>=pd.to_datetime(start)]
 if end: out=out[out.date<=pd.to_datetime(end)]
 if channels: out=out[out.channel.isin(channels)]
 return out
def previous_period(start,end):
 start,end=pd.to_datetime(start),pd.to_datetime(end); days=(end-start).days+1; pe=start-pd.Timedelta(days=1); ps=pe-pd.Timedelta(days=days-1)
 return ps.date().isoformat(),pe.date().isoformat()
