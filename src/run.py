import argparse,json
from pathlib import Path
import pandas as pd
from .db import query,ROOT
from .analytics import segment,baskets,recommend

def main():
    p=argparse.ArgumentParser(); p.add_argument('--cutoff',default='2018-09-01'); p.add_argument('--split',default='2018-06-01'); a=p.parse_args()
    if a.split>=a.cutoff: raise ValueError('split must precede cutoff')
    data={n:query(n,a.cutoff) for n in ('rfm','monthly','cohort','funnel','interactions','payments')}
    for n,df in data.items(): df.to_csv(ROOT/'artifacts'/f'{n}.csv',index=False)
    comparison,best,profiles,points=segment(data['rfm']); rankings,coverage,examples=recommend(data['interactions'],a.split)
    result=dict(source='Olist (locally executed)',cutoff=a.cutoff,split=a.split,segmentation=comparison,best=best,profiles=profiles,points=points,baskets=baskets(data['interactions'][data['interactions'].available<a.split]),ranking=rankings,coverage=coverage,examples=examples)
    for n in ('monthly','cohort','funnel','payments'): result[n]=json.loads(data[n].to_json(orient='records'))
    (ROOT/'artifacts/results.json').write_text(json.dumps(result,default=str,allow_nan=False))
    from .site import export
    export(result)
if __name__=='__main__': main()
