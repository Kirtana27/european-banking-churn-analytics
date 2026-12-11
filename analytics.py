import pandas as pd
from pathlib import Path

def load_data():
    d=pd.read_csv(Path(__file__).parent/'data'/'bank_anonymized.csv')
    assert d[['Exited','HasCrCard','IsActiveMember']].isin([0,1]).all().all()
    d['Age group']=pd.cut(d.Age,[0,29,45,60,float('inf')],labels=['Under 30','30–45','46–60','61+'])
    d['Credit band']=pd.cut(d.CreditScore,[-float('inf'),579,669,float('inf')],labels=['Low','Medium','High'])
    d['Tenure group']=pd.cut(d.Tenure,[-1,2,5,float('inf')],labels=['New','Mid-term','Long-term'])
    threshold=d.loc[d.Balance>0,'Balance'].median()
    d['Balance segment']='Low balance'
    d.loc[d.Balance==0,'Balance segment']='Zero balance'
    d.loc[d.Balance>=threshold,'Balance segment']='High balance'
    d['Activity']=d.IsActiveMember.map({0:'Inactive',1:'Active'})
    return d,threshold

def summary(d,col):
    a=d.groupby(col,observed=True).Exited.agg(Customers='size',Churned='sum').reset_index()
    a['Churn rate (%)']=100*a.Churned/a.Customers
    a['Churn contribution (%)']=100*a.Churned/max(1,d.Exited.sum())
    return a
