from preprocessing.data_cleaning import load_and_clean_data
from analysis.rfm_analysis import create_rfm
from visualization.clustering import perform_clustering

import seaborn as sns
import matplotlib.pyplot as plt
import os

#Load and Clean Data
df = load_and_clean_data('dataset/online_retail_II.csv')

#Create RFM Table
rfm = create_rfm(df)

#Perform Clustering
rfm = perform_clustering(rfm)

#Create Segment Labels

rfm['Segment'] = rfm['Cluster'].map({
    0: 'At Risk',
    1: 'High Value',
    2: 'Occasional',
    3: 'Lost'
})

#Debug Check (IMPORTANT)
print("\nColumns in RFM:\n", rfm.columns)
print("\nSample Data:\n", rfm.head())

#Cluster Summary (Fixed)
cluster_summary = rfm.groupby('Cluster')[['Recency', 'Frequency', 'Monetary']].mean()
print("\nCluster Summary:\n", cluster_summary)


#Create Output Folders
os.makedirs('outputs/plots', exist_ok=True)
os.makedirs('outputs/reports', exist_ok=True)

#Save RFM Data
rfm.to_csv('outputs/reports/rfm_segments.csv', index=False)

#Visualization
plt.figure(figsize=(10, 6))
sns.scatterplot(data=rfm, x='Recency', y='Monetary', hue='Segment')

plt.title("Customer Segmentation (RFM Analysis)")
plt.xlabel("Recency (Days)")
plt.ylabel("Monetary Value")

# Save plot
plt.savefig('outputs/plots/customer_segments.png')

# Show plot
plt.show()