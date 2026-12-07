import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
ROOT=Path(__file__).resolve().parent; OUT=ROOT/'outputs'; OUT.mkdir(exist_ok=True)
df=pd.read_csv(ROOT/'data/loan_portfolio.csv')
# Treat the default_flag as a simulated outcome; do not use it as an input predictor.
summary={'loans':len(df),'default_rate':round(df.default_flag.mean(),4),'total_originated':round(df.loan_amount.sum(),2),'outstanding_balance':round(df.outstanding_balance.sum(),2),'defaulted_balance':round(df.loc[df.default_flag.eq(1),'outstanding_balance'].sum(),2)}
pd.Series(summary,name='value').to_csv(OUT/'portfolio_kpis.csv')
# Credit-score bands
bins=[299,579,639,699,759,850]; labels=['Very Poor','Poor','Fair','Good','Very Good']
df['credit_band']=pd.cut(df.credit_score,bins=bins,labels=labels,include_lowest=True)
by_score=df.groupby('credit_band',observed=False).agg(loans=('loan_id','count'),default_rate=('default_flag','mean'),loan_amount=('loan_amount','sum'),balance=('outstanding_balance','sum')).reset_index(); by_score.to_csv(OUT/'credit_score_risk.csv',index=False)
by_dti=df.assign(dti_band=pd.cut(df.debt_to_income,[0,.1,.2,.3,.4,.8],labels=['<=10%','10-20%','20-30%','30-40%','>40%'],include_lowest=True)).groupby('dti_band',observed=False).agg(loans=('loan_id','count'),default_rate=('default_flag','mean'),balance=('outstanding_balance','sum')).reset_index(); by_dti.to_csv(OUT/'dti_risk.csv',index=False)
by_purpose=df.groupby('loan_purpose').agg(loans=('loan_id','count'),default_rate=('default_flag','mean'),originated=('loan_amount','sum'),balance=('outstanding_balance','sum')).reset_index(); by_purpose.to_csv(OUT/'purpose_portfolio.csv',index=False)
by_emp=df.groupby('employment_type').agg(loans=('loan_id','count'),default_rate=('default_flag','mean'),avg_income=('annual_income','mean'),balance=('outstanding_balance','sum')).reset_index(); by_emp.to_csv(OUT/'employment_risk.csv',index=False)
fig,ax=plt.subplots(figsize=(8,4)); by_score.plot.bar(x='credit_band',y='default_rate',ax=ax,legend=False); ax.set_ylabel('Default rate'); ax.set_title('Simulated default rate by credit score band'); plt.tight_layout(); fig.savefig(OUT/'default_by_credit_band.png',dpi=140)
print(pd.Series(summary).to_string()); print('Outputs written to',OUT)
