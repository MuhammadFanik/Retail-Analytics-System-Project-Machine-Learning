import pandas as pd
import numpy as np
from src.analytics import metrics,baskets,recommend

def test_metrics():
    assert np.allclose(metrics([1,2,3],{1,3},3),[2/3,1,(1+1/2)/(1+1/np.log2(3))])
def test_baskets():
    d=pd.DataFrame({'order_id':[1,1,1,2,3],'product':['a','a','b','a','c']})
    r=next(x for x in baskets(d) if x['lhs']=='a'); assert r['support']==1/3 and r['confidence']==.5 and r['lift']==1.5

def test_recommend():
    rows=[]
    for u in range(8):
        for j in (u%4,(u+1)%4): rows.append((str(u),str(j),'2020-01-01','2020-01-02'))
        rows.append((str(u),str((u+2)%4),'2020-03-01','2020-03-02'))
    d=pd.DataFrame(rows,columns=['customer','product','purchased','available']); r,c,e=recommend(d,'2020-02-01',2)
    assert c['evaluated_users']==8 and len(r)==3 and all(0<=x['ndcg']<=1 for x in r)
    assert all(not set(v)&set(x['history']) for x in e for v in x['recommendations'].values())
