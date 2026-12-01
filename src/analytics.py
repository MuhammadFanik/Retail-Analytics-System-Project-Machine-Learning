"""Unsupervised customer analysis and implicit-feedback ranking."""
from collections import Counter
from itertools import combinations
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans,AgglomerativeClustering,DBSCAN
from sklearn.mixture import GaussianMixture
from sklearn.decomposition import PCA,TruncatedSVD
from sklearn.manifold import TSNE
from sklearn.metrics import silhouette_score,davies_bouldin_score
from sklearn.neighbors import NearestNeighbors
SEED=42

def segment(rfm):
    # RFM has long tails; log1p reduces leverage of extreme spend.
    x=StandardScaler().fit_transform(np.log1p(rfm[['recency','frequency','monetary']].clip(lower=0)))
    if len(x)<20: raise ValueError('Need at least 20 customers')
    idx=np.random.default_rng(SEED).choice(len(x),min(3000,len(x)),replace=False)
    s=x[idx]; results=[]; labels={}
    for k in (2,3,4,5,6):
        for name,model in [('KMeans',KMeans(n_clusters=k,n_init=10,random_state=SEED)),('Hierarchical',AgglomerativeClustering(n_clusters=k)),('GMM',GaussianMixture(n_components=k,random_state=SEED,reg_covar=1e-5))]:
            y=model.fit_predict(s); labels[(name,str(k))]=y
    for eps in (.25,.5,.75,1.0): labels[('DBSCAN',str(eps))]=DBSCAN(eps=eps,min_samples=10).fit_predict(s)
    for (name,param),y in labels.items():
        keep=y!=-1; n=len(set(y[keep])); valid=2<=n<keep.sum()
        results.append(dict(model=name,parameter=param,clusters=n,coverage=float(keep.mean()),silhouette=float(silhouette_score(s[keep],y[keep])) if valid else None,db=float(davies_bouldin_score(s[keep],y[keep])) if valid else None))
    # Common full-coverage comparison; exclude noise-heavy models from winner selection.
    eligible=[r for r in results if r['silhouette'] is not None and r['coverage']>=.95]
    if not eligible: raise ValueError('No valid clustering')
    best=max(eligible,key=lambda r:r['silhouette']); y=labels[(best['model'],best['parameter'])]
    sample=rfm.iloc[idx].copy(); sample['cluster']=y
    profile=sample.groupby('cluster')[['recency','frequency','monetary']].agg('median').reset_index(); profile['customers']=sample.groupby('cluster').size().values
    coords=PCA(n_components=2).fit_transform(s); view=TSNE(n_components=2,perplexity=min(30,len(s)-1),random_state=SEED,init='pca',learning_rate='auto').fit_transform(s)
    points=[dict(pca_x=float(a),pca_y=float(b),tsne_x=float(c),tsne_y=float(d),cluster=int(l)) for (a,b),(c,d),l in zip(coords,view,y)]
    return results,best,profile.to_dict('records'),points

def baskets(df,min_support=.0005):
    # One basket per order; repeated units do not inflate support.
    groups=df.groupby('order_id')['product'].agg(lambda x: sorted(set(x))); n=len(groups)
    single=Counter(); pairs=Counter()
    for g in groups: single.update(g); pairs.update(combinations(g,2))
    out=[]
    for (a,b),count in pairs.items():
        if count/n<min_support: continue
        for lhs,rhs in ((a,b),(b,a)):
            out.append(dict(lhs=lhs,rhs=rhs,support=count/n,confidence=count/single[lhs],lift=count*n/(single[lhs]*single[rhs]),count=count))
    return sorted(out,key=lambda r:(r['lift'],r['count']),reverse=True)[:100]

def metrics(ranked,relevant,k):
    hits=np.array([int(i in relevant) for i in ranked[:k]])
    dcg=sum(h/np.log2(j+2) for j,h in enumerate(hits)); ideal=sum(1/np.log2(j+2) for j in range(min(k,len(relevant))))
    return np.array([hits.sum()/k,hits.sum()/len(relevant),dcg/ideal])

def recommend(df,split,k=10):
    # Global chronological cutoff; only purchases delivered by split enter training.
    train=df[(df.purchased<split)&(df.available<split)].drop_duplicates(['customer','product']); test=df[df.purchased>=split]
    users=sorted(train.customer.unique()); items=sorted(train['product'].unique()); ui={v:i for i,v in enumerate(users)}; ii={v:i for i,v in enumerate(items)}
    if min(len(users),len(items))<3: raise ValueError('Insufficient training data')
    mat=csr_matrix((np.ones(len(train)),(train.customer.map(ui),train['product'].map(ii))),shape=(len(users),len(items)))
    pop=np.asarray(mat.sum(axis=0)).ravel(); nn=NearestNeighbors(metric='cosine',algorithm='brute',n_neighbors=min(31,len(items))).fit(mat.T)
    svd=TruncatedSVD(n_components=min(32,len(items)-1,len(users)-1),random_state=SEED); latent=svd.fit_transform(mat); factors=svd.components_
    sums={m:[] for m in ('Popularity','Item-kNN','SVD')}; total=0; known=0; examples=[]
    for user,g in test.groupby('customer'):
        total+=1
        if user not in ui: continue
        u=ui[user]; seen=mat[u].indices; relevant={ii[p] for p in g['product'] if p in ii}-set(seen)
        if not relevant: continue
        known+=1; scores=np.zeros(len(items)); dist,neighbors=nn.kneighbors(mat.T[seen]); np.add.at(scores,neighbors.ravel(),np.maximum(0,1-dist.ravel()))
        rec={}
        for name,raw in [('Popularity',pop),('Item-kNN',scores),('SVD',latent[u]@factors)]:
            score=raw.copy(); score[seen]=-np.inf; ranked=np.lexsort((-pop,-score))[:min(k,len(items)-len(seen))]; sums[name].append(metrics(ranked,relevant,k)); rec[name]=[items[j] for j in ranked]
        if len(examples)<30: examples.append(dict(user=f'Example {len(examples)+1}',history=[items[j] for j in seen],recommendations=rec))
    return [dict(model=m,precision=float(np.mean(v,axis=0)[0]),recall=float(np.mean(v,axis=0)[1]),ndcg=float(np.mean(v,axis=0)[2])) for m,v in sums.items() if v],dict(test_users=total,evaluated_users=known,coverage=known/max(total,1),k=k),examples
