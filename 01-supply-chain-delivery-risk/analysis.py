import os
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data/orders_shipments.csv'; OUT=ROOT/'outputs'; OUT.mkdir(exist_ok=True)
df=pd.read_csv(DATA,parse_dates=['order_date','promised_delivery_date','actual_delivery_date'])
df['delivery_days']=(df.actual_delivery_date-df.order_date).dt.days
df['late_delivery']=((df.actual_delivery_date>df.promised_delivery_date)).astype(int)
summary={
 'orders':int(len(df)), 'late_delivery_rate':round(df.late_delivery.mean(),4),
 'revenue':round(df.revenue.sum(),2),'revenue_at_risk':round(df.loc[df.late_delivery.eq(1),'revenue'].sum(),2),
 'avg_delivery_days':round(df.delivery_days.mean(),2)}
pd.Series(summary,name='value').to_csv(OUT/'overall_kpis.csv')
by_region=df.groupby('region').agg(orders=('order_id','count'),late_rate=('late_delivery','mean'),revenue=('revenue','sum')).reset_index()
by_region.to_csv(OUT/'region_performance.csv',index=False)
by_method=df.groupby('shipping_method').agg(orders=('order_id','count'),late_rate=('late_delivery','mean'),avg_delivery_days=('delivery_days','mean'),revenue_at_risk=('revenue_at_risk','sum')).reset_index()
by_method.to_csv(OUT/'shipping_method_performance.csv',index=False)
by_category=df.groupby('product_category').agg(orders=('order_id','count'),late_rate=('late_delivery','mean'),revenue_at_risk=('revenue_at_risk','sum')).reset_index()
by_category.to_csv(OUT/'category_risk.csv',index=False)
monthly=df.assign(month=df.order_date.dt.to_period('M').astype(str)).groupby('month').agg(orders=('order_id','count'),late_rate=('late_delivery','mean'),revenue=('revenue','sum')).reset_index()
monthly.to_csv(OUT/'monthly_trends.csv',index=False)
fig,ax=plt.subplots(figsize=(8,4)); by_method.sort_values('late_rate').plot.bar(x='shipping_method',y='late_rate',ax=ax,legend=False); ax.set_ylabel('Late delivery rate'); ax.set_title('Late delivery rate by shipping method'); plt.tight_layout(); fig.savefig(OUT/'late_rate_by_method.png',dpi=140)
print(pd.Series(summary).to_string()); print('Outputs written to',OUT)
