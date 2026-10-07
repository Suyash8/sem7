import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load and preprocess data
data = pd.read_csv("customer_segmentation_data.csv")
features = ['Annual_Income', 'Spending_Score', 'Age', 'Purchase_Frequency']
df = data.dropna().drop_duplicates().copy()

print("Records:", len(df))
print("Features:", len(features))
print("Missing values:", df[features].isnull().sum().sum())

# 1. K-Means on Annual Income (High vs Low)
scaler_inc = StandardScaler()
df['inc_cluster'] = KMeans(n_clusters=2, random_state=42, n_init=10).fit_predict(
    scaler_inc.fit_transform(df[['Annual_Income']])
)
high_inc_id = df.groupby('inc_cluster')['Annual_Income'].mean().idxmax()
df['Income_Level'] = df['inc_cluster'].apply(lambda x: 'High' if x == high_inc_id else 'Low')

# 2. K-Means on Spending Score (High vs Low)
scaler_spd = StandardScaler()
df['spd_cluster'] = KMeans(n_clusters=2, random_state=42, n_init=10).fit_predict(
    scaler_spd.fit_transform(df[['Spending_Score']])
)
high_spd_id = df.groupby('spd_cluster')['Spending_Score'].mean().idxmax()
df['Spending_Level'] = df['spd_cluster'].apply(lambda x: 'High' if x == high_spd_id else 'Low')

# 3. Intersect and map to the 3 target groups (excluding Young, frequent purchasers)
target_segments = {
    ('High', 'High'): 'High-income, high-spending customers',
    ('Low', 'Low'):   'Low-income, low-spending customers',
    ('High', 'Low'):  'High-income, low-spending customers'
}

df['Segment'] = [target_segments.get((i, s), None) for i, s in zip(df['Income_Level'], df['Spending_Level'])]
df_3 = df.dropna(subset=['Segment']).copy()

print("\nResults:")
print("Retained customers in 3 groups:", len(df_3))
print("\nCluster Profiles:")
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
print(df_3.groupby('Segment')[features].mean().round(2))

# Plot clusters
plt.figure(figsize=(9, 6))
colors = {
    'High-income, high-spending customers': '#1f77b4',
    'Low-income, low-spending customers': '#d62728',
    'High-income, low-spending customers': '#2ca02c'
}

for segment, color in colors.items():
    sub = df_3[df_3['Segment'] == segment]
    plt.scatter(sub['Annual_Income'], sub['Spending_Score'], label=segment, color=color, alpha=0.85, s=65)

# Plot group centroids
centroids = df_3.groupby('Segment')[['Annual_Income', 'Spending_Score']].mean()
plt.scatter(centroids['Annual_Income'], centroids['Spending_Score'], c='black', marker='X', s=160, label='Centroids')

plt.xlabel("Annual Income ($)")
plt.ylabel("Spending Score (1-100)")
plt.title("Customer Segments (Income & Spending K-Means Intersection)")
plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left', frameon=True)
plt.grid(True)
plt.tight_layout()
plt.savefig("kmeans_clusters.png", dpi=300, bbox_inches='tight')
plt.show()
