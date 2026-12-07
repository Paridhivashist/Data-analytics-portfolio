import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
ROOT=Path(__file__).resolve().parent; OUT=ROOT/'outputs'; OUT.mkdir(exist_ok=True)
df=pd.read_csv(ROOT/'data/clickstream_events.csv',parse_dates=['event_timestamp'])
# Session-level funnel: count sessions reaching each stage, avoiding event-count inflation
stage_order=['view','add_to_cart','checkout','purchase']
session_stage=df.pivot_table(index='session_id',columns='event_name',values='event_id',aggfunc='count',fill_value=0)
for s in stage_order:
 if s not in session_stage: session_stage[s]=0
session_stage=(session_stage[stage_order]>0)
funnel=pd.DataFrame({'stage':stage_order,'sessions':[int(session_stage[s].sum()) for s in stage_order]})
funnel['conversion_from_view']=funnel.sessions/funnel.sessions.iloc[0]
funnel['step_conversion']=funnel.sessions/funnel.sessions.shift(1); funnel.loc[0,'step_conversion']=1
funnel.to_csv(OUT/'funnel_summary.csv',index=False)
# Source/product performance based on session reach and purchase sessions
sess=df.groupby('session_id').agg(user_id=('user_id','first'),traffic_source=('traffic_source','first'),product=('product','first'),device=('device','first'),purchase=('event_name',lambda x:int((x=='purchase').any())),revenue=('purchase_revenue','sum')).reset_index()
by_source=sess.groupby('traffic_source').agg(sessions=('session_id','nunique'),purchasers=('purchase','sum'),revenue=('revenue','sum')).reset_index(); by_source['conversion_rate']=by_source.purchasers/by_source.sessions; by_source.to_csv(OUT/'source_performance.csv',index=False)
by_product=sess.groupby('product').agg(sessions=('session_id','nunique'),purchasers=('purchase','sum'),revenue=('revenue','sum')).reset_index(); by_product['conversion_rate']=by_product.purchasers/by_product.sessions; by_product.to_csv(OUT/'product_performance.csv',index=False)
by_device=sess.groupby('device').agg(sessions=('session_id','nunique'),purchasers=('purchase','sum'),revenue=('revenue','sum')).reset_index(); by_device['conversion_rate']=by_device.purchasers/by_device.sessions; by_device.to_csv(OUT/'device_performance.csv',index=False)
fig,ax=plt.subplots(figsize=(8,4)); ax.bar(funnel.stage,funnel.sessions); ax.set_title('Sessions by funnel stage'); ax.set_ylabel('Sessions'); plt.tight_layout(); fig.savefig(OUT/'funnel.png',dpi=140)
print(funnel.to_string(index=False)); print('Outputs written to',OUT)
