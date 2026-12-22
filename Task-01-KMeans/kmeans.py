
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

X = np.array([
    [1, 2], [2, 1], [2, 3], [3, 2],
    [8, 8], [9, 8], [8, 9], [9, 9],
    [4, 8], [5, 9], [4, 9], [5, 8]
])

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)

kmeans.fit(X)

labels = kmeans.labels_
centroids = kmeans.cluster_centers_

plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', s=100)

plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    color='red',
    marker='X',
    s=200,
    label='Centroids'
)

plt.title('K-Means Clustering')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.show()
