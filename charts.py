import plotly.express as px
import plotly.graph_objects as go
T="plotly_white"
def revenue_trend(df):
 d=df.groupby("date",as_index=False).net_sales.sum(); f=px.line(d,x="date",y="net_sales",markers=True,template=T); f.update_layout(margin=dict(l=10,r=10,t=15,b=10),yaxis_title="Net sales (₹)",xaxis_title=""); return f
def channel_donut(df):
 f=px.pie(df,names="channel",values="net_sales",hole=.6,template=T); f.update_layout(margin=dict(l=5,r=5,t=10,b=5)); return f
def channel_bar(df):
 f=px.bar(df,x="channel",y="net_sales",template=T); f.update_layout(margin=dict(l=10,r=10,t=15,b=10),xaxis_title="",yaxis_title="Revenue (₹)"); return f
def marketing_bar(df):
 if df.empty: return go.Figure().add_annotation(text="No marketing data",showarrow=False)
 f=px.bar(df,x="platform",y=["spend","attributed_revenue"],barmode="group",template=T); f.update_layout(margin=dict(l=10,r=10,t=15,b=10),yaxis_title="Amount (₹)"); return f
def brand_bar(df): return px.bar(df,x="brand",y="net_sales",template=T)
def category_bar(df): return px.bar(df,x="category",y="net_sales",template=T)
def funnel_chart(df):
 if df.empty: return go.Figure().add_annotation(text="No website data",showarrow=False)
 vals=df[["sessions","product_views","add_to_cart","purchases"]].sum(); return go.Figure(go.Funnel(y=["Sessions","Product views","Add to cart","Purchases"],x=vals.values))
def size_chart(df):
 d=df.groupby("size",as_index=False).units_sold.sum(); return px.bar(d,x="size",y="units_sold",template=T)
