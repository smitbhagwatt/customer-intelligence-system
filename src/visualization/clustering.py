from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import numpy as np

def perform_clustering(rfm, n_clusters=4):
    
    # Log transform (important)
    rfm_log = rfm[['Recency', 'Frequency', 'Monetary']].copy()
    rfm_log['Monetary'] = np.log1p(rfm_log['Monetary'])
    rfm_log['Frequency'] = np.log1p(rfm_log['Frequency'])

    # Scale
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm_log)

    # KMeans
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

    return rfm