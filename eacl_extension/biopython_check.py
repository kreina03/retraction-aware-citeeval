import pandas as pd
df = pd.read_pickle(r'C:\Users\kezia\Documents\retraction-aware-citeeval\data\interim\retrieval_stage2.pkl')
print(df.columns.tolist())

r = df.iloc[0]
print('claim:', r['claim'][:70])
print('n candidates:', len(r['candidates']) if r['candidates'] is not None else 0)
if r['candidates']:
    c0 = r['candidates'][0]
    print('candidate keys:', list(c0.keys()))
    print('abstract is text:', isinstance(c0.get('abstract'), str))
    print('abstract sample:', str(c0.get('abstract'))[:150])

# how many claims have at least one usable candidate
has = df['candidates'].apply(lambda x: len(x) if x is not None else 0)
print()
print('claims with >=1 candidate:', (has > 0).sum(), '/', len(df))
print('total candidate abstracts:', int(has.sum()))