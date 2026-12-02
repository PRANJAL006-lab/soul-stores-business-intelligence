from core.sample_data import build_sample_bundle
def test_sample_data_tables():
 b=build_sample_bundle()
 assert {"daily_sales","ads_daily","brand_sales","category_sales","website_funnel","inventory_size"}<=set(b)
 assert not b["daily_sales"].empty
