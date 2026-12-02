import pandas as pd
from core.filters import filter_sales,previous_period
def test_filter_sales():
 d=pd.DataFrame({"date":pd.to_datetime(["2025-04-01","2025-04-02"]),"channel":["Web","Retail"],"net_sales":[10,20],"orders":[1,2],"units":[1,2]})
 assert len(filter_sales(d,"2025-04-02","2025-04-02",["Retail"]))==1
def test_previous_period():
 assert previous_period("2025-04-10","2025-04-19")==("2025-03-31","2025-04-09")
