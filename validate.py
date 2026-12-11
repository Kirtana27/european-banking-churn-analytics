from analytics import load_data, summary
import pandas as pd
import sqlite3

def main():
    d,t=load_data()
    assert not d.isna().any().any()
    assert d.Exited.isin([0,1]).all()
    assert (d.Balance>=0).all()
    assert len(d)==10000 and d.Exited.sum()==2037
    for col in ['Geography','Age group','Credit band','Tenure group','Balance segment','Activity']:
        s=summary(d,col)
        assert s.Customers.sum()==len(d) and s.Churned.sum()==d.Exited.sum()
    with sqlite3.connect(':memory:') as con:
        d.to_sql('customers',con,index=False)
        q=pd.read_sql_query('SELECT AVG(Exited)*100 AS rate FROM customers',con)
        assert abs(q.rate.iloc[0]-d.Exited.mean()*100)<1e-8
    print('PASS: dataset, segmentation totals and SQL/Python churn agreement')
if __name__=='__main__': main()
