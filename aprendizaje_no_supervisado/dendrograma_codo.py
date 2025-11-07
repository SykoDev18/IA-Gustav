import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import dendrogram, linkage, fcluster

# --- 1. Cargar dataset ---
df = pd.read_csv("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\Data\\fisheriris.csv")

print("Primeras filas del dataset:")
print(df.head())

# --- 2. Seleccionar solo columnas numéricas ---
X = df.select_dtypes(include=['float64', 'int64']).values

# Escalar datos
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# =====================================================
# PARTE A: Método del Codo (para K-Means)
# =====================================================
wcss = []
K = range(1, 11)

for k in K:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(8,5))
plt.plot(K, wcss, 'bo-', markersize=8)
plt.xlabel("Número de clusters (k)")
plt.ylabel("WCSS (Inercia)")
plt.title("Método del Codo para elegir k (Iris)")
plt.grid(True)
plt.show()

# --- 3. Encontrar el "codo" automáticamente ---
p1, p2 = np.array([1, wcss[0]]), np.array([10, wcss[-1]])
distancias = []
for i in range(len(K)):
    p = np.array([K[i], wcss[i]])
    dist = np.abs(np.cross(p2-p1, p1-p)) / np.linalg.norm(p2-p1)
    distancias.append(dist)

k_optimo = K[np.argmax(distancias)]
print(f"\n📌 El número ideal de clusters detectado es: k = {k_optimo}")

# =====================================================
# PARTE B: Clustering Jerárquico + Dendrograma
# =====================================================
Z = linkage(X_scaled, method='ward')

plt.figure(figsize=(12,6))
dendrogram(
    Z,
    truncate_mode="lastp",
    p=30,
    leaf_rotation=90.,
    leaf_font_size=10.,
    show_contracted=True,
    color_threshold=10
)
plt.title("Dendrograma del dataset Iris (ward linkage)")
plt.xlabel("Muestras / Clusters")
plt.ylabel("Distancia")
plt.show()

# =====================================================
# PARTE C: Cortar dendrograma usando k_optimo
# =====================================================
clusters = fcluster(Z, k_optimo, criterion='maxclust')
df['Cluster_Jerarquico'] = clusters

print("\n📌 Asignación de clusters jerárquicos (primeras filas):")
print(df[['Cluster_Jerarquico']].head())
