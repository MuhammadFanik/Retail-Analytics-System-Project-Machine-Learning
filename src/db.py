"""Load the four core Olist relations into a disposable MySQL database."""
import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine,text
ROOT=Path(__file__).resolve().parents[1]
TABLES={'customers':'customers','orders':'orders','items':'order_items','payments':'order_payments'}
def engine():
    return create_engine(os.environ['DATABASE_URL'],pool_pre_ping=True)
def load():
    from sqlalchemy.types import String,DateTime,Float,Integer
    e=engine()
    frames={}
    for table,suffix in TABLES.items():
        df=pd.read_csv(ROOT/'data/raw'/f'olist_{suffix}_dataset.csv')
        for col in df:
            if col.endswith('_date') or col.endswith('_timestamp') or col=='order_approved_at': df[col]=pd.to_datetime(df[col],errors='raise')
        frames[table]=df
    keys={'customers':['customer_id'],'orders':['order_id'],'items':['order_id','order_item_id'],'payments':['order_id','payment_sequential']}
    for t,cols in keys.items():
        if frames[t][cols].isna().any().any() or frames[t].duplicated(cols).any(): raise ValueError(f'Invalid key: {t}')
    for t,col,parent in [('orders','customer_id','customers'),('items','order_id','orders'),('payments','order_id','orders')]:
        if not frames[t][col].isin(frames[parent][col]).all(): raise ValueError(f'Orphan rows: {t}')
    for t,df in frames.items():
        types={c: (DateTime() if pd.api.types.is_datetime64_any_dtype(df[c]) else Integer() if pd.api.types.is_integer_dtype(df[c]) else Float() if pd.api.types.is_numeric_dtype(df[c]) else String(255)) for c in df}
        df.to_sql(t,e,if_exists='replace',index=False,dtype=types,chunksize=1000)
        with e.begin() as con: con.execute(text(f'ALTER TABLE {t} ADD PRIMARY KEY ({", ".join(keys[t])})'))
    with e.begin() as con:
        con.execute(text('CREATE INDEX idx_orders_customer ON orders(customer_id)'))
        con.execute(text('CREATE INDEX idx_orders_date ON orders(order_purchase_timestamp)'))
        con.execute(text('CREATE INDEX idx_items_product ON items(product_id)'))
def query(name,cutoff):
    if name not in {'rfm','monthly','cohort','funnel','interactions','payments'}: raise ValueError('Unknown query')
    with engine().connect() as con: return pd.read_sql(text((ROOT/'sql'/f'{name}.sql').read_text()),con,params={'cutoff':cutoff})
if __name__=='__main__': load()
