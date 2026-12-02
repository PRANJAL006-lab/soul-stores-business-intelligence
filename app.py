from dash import Dash, html, dcc, Input, Output, State, ctx
import dash_bootstrap_components as dbc
import pandas as pd
from config import APP_TITLE, DEFAULT_FY_START, DEFAULT_FY_END
from core.data_loader import load_data_bundle
from core.filters import filter_sales, previous_period
from core.kpi_engine import executive_kpis, channel_summary, marketing_summary, website_summary, inventory_summary
from components.layout import build_header, build_sidebar, kpi_card, section_title
from components.charts import revenue_trend, channel_donut, channel_bar, marketing_bar, brand_bar, category_bar, funnel_chart, size_chart
from services.insight_service import generate_insights
from services.export_service import export_csv, export_pdf

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP], suppress_callback_exceptions=True, title=APP_TITLE)
server = app.server
bundle = load_data_bundle()
sales, ads = bundle["daily_sales"], bundle["ads_daily"]
brands, categories = bundle["brand_sales"], bundle["category_sales"]
website, inventory = bundle["website_funnel"], bundle["inventory_size"]

def opts(s):
    return [{"label": str(v), "value": str(v)} for v in sorted(s.dropna().unique())]

min_date, max_date = pd.to_datetime(sales.date).min().date(), pd.to_datetime(sales.date).max().date()
MODULES = {
 "sales":("Sales Intelligence","Daily, weekly and monthly sales analysis.",["Net sales","Orders","AOV","Units sold"],"Daily Sales: date, channel, net_sales, orders, units."),
 "marketing":("Marketing Performance","Paid media platform and campaign efficiency.",["Spend","Attributed revenue","ROAS","CPA","CTR","CPC"],"Ads Daily: date, platform, spend, attributed_revenue, clicks, impressions, conversions."),
 "brand":("Brand Performance","Brand-level revenue, margin, discounts and returns.",["Revenue share","Units","Orders","Gross margin"],"Brand Sales aggregate sheet."),
 "product":("Category & Product Intelligence","Category and SKU performance.",["Category revenue","SKU sales","Discount rate","Return rate"],"Category Sales and product performance data."),
 "website":("Website & Conversion","Traffic acquisition and ecommerce funnel.",["Sessions","Add-to-cart rate","Conversion rate"],"Website Funnel monthly aggregate sheet."),
 "customers":("Customer Intelligence","Customer segment value and repeat behaviour.",["Customer count","Repeat rate","Segment revenue","AOV"],"Customer Segments aggregate data."),
 "inventory":("Inventory & Size Intelligence","Size demand, stock availability and replenishment.",["Closing stock","Sell-through","Stockout risk"],"Inventory Size: category, size, units_sold, closing_stock."),
 "creative":("Creative & Influencer Intelligence","Creative and influencer performance.",["Reach","Engagement","Spend","Attributed sales"],"Creative Influencer performance data."),
 "blackfriday":("Black Friday Intelligence","Event-specific campaign reporting.",["Event revenue","Orders","AOV","ROAS"],"Black Friday event-level data.")
}

app.layout = dbc.Container(fluid=True, className="app-shell", children=[
 build_header(bundle["source_status"]),
 dbc.Row([dbc.Col(build_sidebar(),md=2), dbc.Col(html.Div(id="page-content"),md=10)], className="g-0"),
 html.Footer("Soul Stores BI • Prototype • Asia/Kolkata", className="footer"),
 dcc.Download(id="download-data")
])

def overview():
 return html.Div([
  html.Div([html.Div([html.H2("Executive Overview"),html.P("A consolidated view of revenue, marketing efficiency and operating health.")]),dbc.Button("Export PDF",id="export-pdf",outline=True,color="dark")],className="page-heading"),
  dbc.Card(dbc.CardBody([
   dbc.Row([
    dbc.Col([dbc.Label("Reporting period"),dcc.DatePickerRange(id="date-range",min_date_allowed=min_date,max_date_allowed=max_date,start_date=max(min_date,pd.Timestamp(DEFAULT_FY_START).date()),end_date=min(max_date,pd.Timestamp(DEFAULT_FY_END).date()))],md=4),
    dbc.Col([dbc.Label("Channel"),dcc.Dropdown(id="channel-filter",options=opts(sales.channel),multi=True)],md=2),
    dbc.Col([dbc.Label("Brand"),dcc.Dropdown(id="brand-filter",options=opts(brands.brand),multi=True)],md=2),
    dbc.Col([dbc.Label("Category"),dcc.Dropdown(id="category-filter",options=opts(categories.category),multi=True)],md=2),
    dbc.Col([dbc.Label("Comparison"),dcc.Dropdown(id="comparison-filter",options=[{"label":"Previous equal-length period","value":"previous"},{"label":"None","value":"none"}],value="previous",clearable=False)],md=2)
   ],className="g-3"),
   dbc.Row([dbc.Col(dbc.Button("Apply filters",id="apply-filters",color="primary"),md=2),dbc.Col(dbc.Button("Reset",id="reset-filters",outline=True),md=2),dbc.Col(html.Div(id="filter-status"),md=8)],className="mt-3")
  ]),className="filter-card"),
  html.Div(id="kpi-grid",className="kpi-grid"),
  dbc.Row([dbc.Col(dbc.Card(dbc.CardBody([section_title("Revenue trend","Daily net sales"),dcc.Graph(id="revenue-chart") ])),lg=8),dbc.Col(dbc.Card(dbc.CardBody([section_title("Channel contribution","Share of net sales"),dcc.Graph(id="channel-donut")])),lg=4)],className="g-3 mb-3"),
  dbc.Row([dbc.Col(dbc.Card(dbc.CardBody([section_title("Channel comparison","Revenue by channel"),dcc.Graph(id="channel-bar")])),lg=6),dbc.Col(dbc.Card(dbc.CardBody([section_title("Paid media","Spend and attributed revenue"),dcc.Graph(id="marketing-chart")])),lg=6)],className="g-3 mb-3"),
  dbc.Row([dbc.Col(dbc.Card(dbc.CardBody([section_title("Brand performance","Aggregate summary"),dcc.Graph(id="brand-chart")])),lg=6),dbc.Col(dbc.Card(dbc.CardBody([section_title("Category performance","Aggregate summary"),dcc.Graph(id="category-chart")])),lg=6)],className="g-3 mb-3"),
  dbc.Row([dbc.Col(dbc.Card(dbc.CardBody([section_title("Website funnel","Monthly aggregate events"),dcc.Graph(id="funnel-chart")])),lg=6),dbc.Col(dbc.Card(dbc.CardBody([section_title("Size demand","Units sold by size"),dcc.Graph(id="size-chart")])),lg=6)],className="g-3 mb-3"),
  dbc.Card(dbc.CardBody([section_title("Executive insights","Rule-based observations"),html.Div(id="insight-list")]))
 ])

def module_page(key):
 name,purpose,kpis,requirements=MODULES[key]
 return dbc.Card(dbc.CardBody([dbc.Badge("ROADMAP",color="secondary"),html.H2(name),html.P(purpose),html.H5("Planned KPIs"),html.Ul([html.Li(x) for x in kpis]),html.H5("Data requirements"),html.P(requirements),dbc.Alert("This module is a roadmap placeholder. Detailed results are not fabricated.",color="info")]))

@app.callback(Output("page-content","children"),Input("nav","active_item"))
def route_page(active):
 return overview() if not active or active=="overview" else module_page(active) if active in MODULES else overview()

@app.callback(
 Output("kpi-grid","children"),Output("revenue-chart","figure"),Output("channel-donut","figure"),Output("channel-bar","figure"),Output("marketing-chart","figure"),Output("brand-chart","figure"),Output("category-chart","figure"),Output("funnel-chart","figure"),Output("size-chart","figure"),Output("insight-list","children"),Output("filter-status","children"),
 Input("apply-filters","n_clicks"),Input("reset-filters","n_clicks"),
 State("date-range","start_date"),State("date-range","end_date"),State("channel-filter","value"),State("brand-filter","value"),State("category-filter","value"),State("comparison-filter","value"))
def update_dashboard(apply_clicks,reset_clicks,start,end,channels,selected_brands,selected_categories,comparison):
 if ctx.triggered_id=="reset-filters": start,end,channels,selected_brands,selected_categories=str(min_date),str(max_date),None,None,None
 df=filter_sales(sales,start,end,channels)
 empty={"data":[],"layout":{"annotations":[{"text":"No data for selected filters","showarrow":False}]}}
 if df.empty: return [],empty,empty,empty,empty,empty,empty,empty,empty,dbc.Alert("No matching records.",color="warning"),"No data"
 prev=pd.DataFrame()
 if comparison=="previous":
  ps,pe=previous_period(start,end); prev=filter_sales(sales,ps,pe,channels)
 cards=[kpi_card(x["label"],x["value"],x.get("change"),x.get("definition","")) for x in executive_kpis(df,prev,ads,start,end)]
 bdf=brands[brands.brand.isin(selected_brands)] if selected_brands else brands.copy()
 cdf=categories[categories.category.isin(selected_categories)] if selected_categories else categories.copy()
 ch=channel_summary(df); mkt=marketing_summary(ads,start,end); web=website_summary(website,start,end); inv=inventory_summary(inventory)
 insights=generate_insights(df,ch,bdf,cdf,mkt,web,inv)
 nodes=dbc.ListGroup([dbc.ListGroupItem([html.Div(x["observation"],className="insight-title"),html.Div(x["metric"]+" • "+x["implication"],className="insight-detail"),html.Div("Suggested action: "+x["action"],className="insight-action")]) for x in insights])
 return cards,revenue_trend(df),channel_donut(ch),channel_bar(ch),marketing_bar(mkt),brand_bar(bdf),category_bar(cdf),funnel_chart(web),size_chart(inv),nodes,f"{len(df):,} daily channel records • {start} to {end} • {bundle['source_status']}"

@app.callback(Output("download-data","data"),Input("export-pdf","n_clicks"),State("date-range","start_date"),State("date-range","end_date"),prevent_initial_call=True)
def download_pdf(n,start,end):
 return dcc.send_bytes(export_pdf(filter_sales(sales,start,end,None),ads,start,end),"soul_stores_demo_report.pdf")

if __name__=="__main__":
 app.run(debug=True,host="127.0.0.1",port=8050)
