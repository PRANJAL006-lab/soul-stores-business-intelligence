from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
def export_csv(df): return df.to_csv(index=False)
def export_excel(df):
 from io import BytesIO
 import pandas as pd
 b=BytesIO()
 with pd.ExcelWriter(b,engine="openpyxl") as w: df.to_excel(w,index=False,sheet_name="Filtered Sales")
 b.seek(0); return b.getvalue()
def export_pdf(df,ads,start,end):
 b=BytesIO(); p=canvas.Canvas(b,pagesize=A4); _,h=A4; y=h-55
 p.setFont("Helvetica-Bold",16); p.drawString(45,y,"Soul Stores - Executive BI Demo Report"); y-=28
 p.setFont("Helvetica",10)
 for line in [f"Period: {start} to {end}","SIMULATED DATA - NOT ACTUAL BUSINESS RESULTS",f"Net revenue: INR {df.net_sales.sum():,.0f}",f"Orders: {df.orders.sum():,.0f}",f"Paid media spend: INR {ads.spend.sum():,.0f}"]:
  p.drawString(45,y,line); y-=20
 p.save(); b.seek(0); return b.getvalue()
