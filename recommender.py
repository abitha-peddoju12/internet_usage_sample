# recommender.py

def generate_recommender(df):
    res = []
    if df['usage_kwh'].mean() > 1.5:
        res.append("Consider using high-power devices efficiently.")
    if df['usage_kwh'].max() > 3:
        res.append("High voltage usage detected: check your appliances.")
    return res