import streamlit as st 
import pandas as pd 

# App title 
st.title ("Christmas Tree Sales Unsupervised Learning App")

st.write(

    "Explore U.S Christmas Tree sales using unsupervised machine learning. "
)

st.write(
    "This app uses Christmas tree sales data from 2010 to 2016 to explore patterns in tree prices, quantities sold, and total sales using K-Means Clustering, Hierarchical Clustering, and Principal Component Analysis (PCA)."
)

# 1. Choose your data
st.header("1. Choose your data")

data_option = st.selectbox(
    "How would you like to provide your data?",
    ["Use Christmas tree sample dataset", "Upload my own CSV file"]
)

if data_option == "Use Christmas tree sample dataset":
    sample_data = pd.read_csv("christmas_trees.csv")
    st.write("Christmas tree sample dataset selected")

else:
    uploaded_file = st.file_uploader("Upload your CSV file", type="csv")

    if uploaded_file:
        sample_data = pd.read_csv(uploaded_file)
    else:
        st.write("Please upload a CSV file.")
        st.stop()

st.dataframe(sample_data)


# Choose your features

st.header("2. Choose your features")

numeric_columns = sample_data.select_dtypes(include="number").columns

features = st.multiselect(
    "Select your features",
    numeric_columns
)

if len(features) < 2:
    st.write("Please select at least two features.")
    st.stop()

X = sample_data[features].dropna()

st.dataframe(X)

# Standardize Data

from sklearn.preprocessing import StandardScaler

st.header("3. Feature Scaling")

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

st.write("The selected features have been standardized.")

## K-Means Clustering

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

st.header("4.K-Means Clustering")

st.write("K-Means groups observations based on their similarities.")

k = st.slider("Select the number of clusters", 2, 5, 2)

kmeans = KMeans(n_clusters=k, random_state=42)

clusters = kmeans.fit_predict(X_scaled)

st.write("Cluster assignments:", clusters)

st.write("Silhouette Score:", silhouette_score(X_scaled, clusters))

# K-Means Visualization 

from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

st.subheader("5.K-Means Cluster Visualization")

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

fig, ax = plt.subplots()

scatter = ax.scatter(X_pca[:, 0], X_pca[:, 1],
                     c=clusters, cmap="viridis")

ax.set_xlabel("Principal Component 1")
ax.set_ylabel("Principal Component 2")
ax.set_title("K-Means Clusters")

st.pyplot(fig)

st.write("Each point represents an observation, "
"and each color represents a different cluster. " 
"PCA reduces the data to two dimensions for visualization.")


## Hierarchical Clustering 

from sklearn.cluster import AgglomerativeClustering 

st.header("6. Hierarchical Clustering")

st.write("Hierarchical clustering groups similar observations by gradually merging smaller clusters into larger clusters.")

k_hierarchical = st.slider(
    "Select the number of hierarchical clusters", 2, 5, 2
)

agg = AgglomerativeClustering(
    n_clusters=k_hierarchical, linkage="ward"
)

cluster_labels = agg.fit_predict(X_scaled)

st.write("Cluster assignments:", cluster_labels) 

##Hierarchical clustering visualization

from scipy.cluster.hierarchy import linkage, dendrogram

st.subheader("Hierarchical Clustering Dendrogram")

Z = linkage(X_scaled, method="ward")

fig, ax = plt.subplots(figsize=(10, 6))

dendrogram(Z, ax=ax)

plt.xlabel("Observations")
plt.ylabel("Distance")
plt.title("Hierarchical Clustering Dendrogram")

st.pyplot(fig)

st.write("The dendrogram shows how observations are grouped together based on similarity. " \
"Observations that merge at lower distances are more similar.")

## Principal Component Analysis 

st.header("7. Principal Component Analysis (PCA)")

st.write("PCA reduces the number of features while preserving as much variation in the dataset as possible.")

n_components = st.slider(
    "Select the number of principal components",
    1, min(X_scaled.shape), 2
)

pca = PCA(n_components=n_components)

X_pca = pca.fit_transform(X_scaled)

explained_variance = pca.explained_variance_ratio_

st.write("Explained Variance Ratio:", explained_variance)

## PCA Loadings 

st.subheader("PCA Loadings")

loadings_df = pd.DataFrame(
    pca.components_,
    columns=features,
    index=[f'PC{i+1}' for i in range(pca.n_components_)]
)

st.dataframe(loadings_df)

## PCA Visualization 

st.subheader("Explained Variance")

fig, ax = plt.subplots()

ax.bar(range(1, n_components + 1), explained_variance)

plt.xlabel("Principal Component")
plt.ylabel("Explained Variance")
plt.title("Variance Explained by Each Principal Component")

st.pyplot(fig)

st.write("This graph shows how much of the original data's variation is captured by each principal component. " \
"Higher values indicate that more information is retained.")



## Diagnostic 

st.subheader("Elbow Method")

wcss = []
ks = range(2, 6)

for k in ks:
    km = KMeans(n_clusters=k, random_state=42)
    km.fit(X_scaled)
    wcss.append(km.inertia_)

fig, ax = plt.subplots()

ax.plot(ks, wcss, marker="o")

plt.xlabel("Number of Clusters")
plt.ylabel("Within-Cluster Sum of Squares")
plt.title("Elbow Method")

st.pyplot(fig)

st.write("The elbow method helps determine the appropriate number of " \
"clusters by identifying where adding more clusters produces smaller improvements.")