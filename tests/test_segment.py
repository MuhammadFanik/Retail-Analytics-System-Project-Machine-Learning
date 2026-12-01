import numpy as np
import pandas as pd
from src.analytics import segment

def test_segment():
    rng=np.random.default_rng(42)
    df=pd.DataFrame({'recency':np.r_[rng.integers(1,10,40),rng.integers(70,100,40)],'frequency':np.r_[rng.integers(5,10,40),rng.integers(1,3,40)],'monetary':np.r_[rng.integers(200,500,40),rng.integers(10,50,40)]})
    r,b,p,v=segment(df); assert len(r)==19 and len(v)==80 and sum(x['customers'] for x in p)==80
