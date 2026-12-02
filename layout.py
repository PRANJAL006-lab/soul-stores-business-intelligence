import dash_bootstrap_components as dbc
from dash import html
def build_header(status):
 return dbc.Navbar(dbc.Container([dbc.NavbarBrand([html.Span("SOUL",className="brand-mark")," STORES | BUSINESS INTELLIGENCE"],className="fw-bold"),dbc.Badge(status,color="warning" if "SIMULATED" in status else "success")],fluid=True),color="dark",dark=True,className="topbar")
def build_sidebar():
 items=[("overview","Executive Overview"),("sales","Sales Intelligence"),("marketing","Marketing Performance"),("brand","Brand Performance"),("product","Category & Product"),("website","Website & Conversion"),("customers","Customer Intelligence"),("inventory","Inventory & Size"),("creative","Creative & Influencer"),("blackfriday","Black Friday")]
 return dbc.Nav([dbc.NavLink(label,href="#",active="exact",id=f"nav-{key}",className="side-link") for key,label in items],vertical=True,pills=True,id="nav",className="sidebar")
def kpi_card(label,value,change=None,definition=""):
 return dbc.Card(dbc.CardBody([html.Div(label,className="kpi-label"),html.Div(value,className="kpi-value"),html.Div(change or "—",className="kpi-change"),html.Div(definition,className="kpi-definition")]),className="kpi-card")
def section_title(title,subtitle): return html.Div([html.H5(title,className="section-title"),html.P(subtitle,className="section-subtitle")])
