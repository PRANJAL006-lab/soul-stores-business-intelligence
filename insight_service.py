def generate_insights(sales,channels,brands,categories,marketing,website,inventory):
 out=[]
 if not marketing.empty:
  spend=marketing.spend.sum(); attributed=marketing.attributed_revenue.sum(); roas=attributed/spend if spend else 0
  out.append({"observation":f"Paid media platform ROAS is {roas:.2f}x.","metric":f"Attributed revenue ₹{attributed:,.0f} / spend ₹{spend:,.0f}","implication":"Platform attribution is not necessarily incremental business revenue.","action":"Compare platform ROAS with blended MER and contribution margin."})
 if not channels.empty:
  top=channels.sort_values("net_sales",ascending=False).iloc[0]
  out.append({"observation":f"{top.channel} is the largest selected-period sales channel.","metric":f"Net sales ₹{top.net_sales:,.0f}","implication":"It has the highest reported revenue in this view.","action":"Review channel margin and operating costs before reallocating budget."})
 if not out: out.append({"observation":"Not enough data for a reliable observation.","metric":"Data availability","implication":"Some insight rules require populated source tables.","action":"Check source data and selected dates."})
 return out
