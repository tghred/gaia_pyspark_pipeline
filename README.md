
#  Gaia DR3 Stellar Cluster Analytics Pipeline

An end-to-end Big Data & Machine Learning pipeline designed to query, clean, and cluster astronomical data from the **Gaia DR3** archive using **PySpark** and **DBSCAN**. The pipeline isolates open stellar clusters (such as the Pleiades / M45) using kinematic and photometric parameters.

---
# gaia_pyspark_pipeline

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23212068.svg)](https://doi.org/10.5281/zenodo.23212068)
[![Release](https://img.shields.io/github/v/release/tghred/gaia_pyspark_pipeline?color=blue)](https://github.com/tghred/gaia_pyspark_pipeline/releases/tag/v1.0.1)

A PySpark distributed processing framework for astronomical data reduction, cleaning, and spatial/kinematic clustering using Gaia DR3 catalog data.

---

## Citation

If you use `gaia_pyspark_pipeline` in your research, please cite this release:

```bibtex
@software{taghred_salah_ashry_2026_23212068,
  author       = {Taghred Salah Ashry},
  title        = {tghred/gaia_pyspark_pipeline: v1.0.1},
  month        = oct,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.0.1},
  doi          = {10.5281/zenodo.23212068},
  url          = {[https://doi.org/10.5281/zenodo.23212068](https://doi.org/10.5281/zenodo.23212068)}
}
```
## 📌 Features

- **Automated ADQL Retrieval:** Queries Gaia DR3 archive via `astroquery` for target sky coordinates and radii.
- **Scalable Data Cleaning:** Utilizes **PySpark** for distributed data filtering, quality control, and handling missing stellar entries.
- **Kinematic Clustering:** Implements **DBSCAN** (Density-Based Spatial Clustering of Applications with Noise) on proper motion parameters (`pmra`, `pmdec`).
- **Astrophysical Validation:** Automatically generates Vector Point Diagrams (VPD) and Color-Magnitude Diagrams (CMD) for physical cluster verification.
- **Performance Benchmarking:** Built-in benchmarking module to measure PySpark cleaning scalability across dataset sizes.

---

## 🛠️ Tech Stack & Dependencies

- **Language:** Python 3.10+
- **Big Data Processing:** Apache Spark / PySpark
- **Machine Learning:** Scikit-Learn (DBSCAN)
- **Data Manipulation:** Pandas, NumPy
- **Visualizations:** Matplotlib, Seaborn
- **Astrophysics:** Astroquery (Gaia Archive)

---

## 📁 Repository Structure

```text
gaia_pyspark_pipeline/
<<<<<<< HEAD
├── src/
│   └── gaia_pipeline/
│       ├── __init__.py          # ← الملف الذي تراجعينه
│       ├── fetch_data.py
│       ├── spark_cleaner.py
│       ├── clustering.py
│       └── version.py           # (اختياري) لتخزين __version__ فقط
├── tests/
│   ├── __init__.py
│   ├── test_fetch_data.py
│   ├── test_spark_cleaner.py
│   └── test_clustering.py
├── examples/
│   └── pleiades_analysis.ipynb
├── docs/
│   └── ...
├── pyproject.toml               # ← هنا تُعرّف الحزمة والنسخة
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── paper.md
├── paper.bib
└── .github/
    └── workflows/
        └── ci.yml
=======
├── examples/
│   └── run_pipeline.py       # Main execution entry point
|   └── demo.ipynb      #demonstrates the end-to-end workflow of gaia_pyspark_pipeline 

├── gaia_pipeline/
│   ├── __init__.py
│   ├── clustering.py         # DBSCAN ML model & astrophysical plots (VPD, CMD)
│   ├── fetch_data.py         # Queries Gaia DR3 database using ADQL
│   ├── raw_gaia_data.parquet # Raw cached Gaia dataset
│   └── spark_cleaner.py      # PySpark pipeline for data cleaning & benchmarking
├── tests/
│   └── test_pipeline.py      # Unit tests for pipeline components

├── docs/                 # Documentation files
│   └── index.md

├── .gitattributes
├── LICENSE                   # Project license
├── paper.bib                 # Bibliography for academic paper
├── paper.md                  # JOSS paper manuscript
├── README.md                 # Project documentation
└── requirements.txt          # Project dependencies
└── CONTRIBUTING.md           # Contributing to gaia_pyspark_pipeline
```

```
## 🚀 Quick Start & Installation

### 1. Clone the Repository

```bash
git clone [https://github.com/tghred/gaia_pyspark_pipeline.git](https://github.com/tghred/gaia_pyspark_pipeline.git)
cd gaia_pyspark_pipeline

```

### 2. Install Dependencies

```bash
pip install -r requirements.txt

```

### 3. Run the Full Pipeline

```bash
python examples/run_pipeline.py

```

### 4. Run Unit Tests

```bash
pytest tests/

```

---


## 5. Prerequisites 

To run this pipeline smoothly, you have two options:

### Option 1: Google Colab (Recommended)
No local installation required! You can run the entire pipeline directly in your browser using Google Colab:
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1M21e0t9Plmoyo3y0_FISd9-TKlMRqY_n?usp=sharing)


### Option 2: Local Environment 
If you prefer running it locally, ensure you have the following installed:
* **Python** (version 3.8 or higher)
* **Java (JDK)** (version 8 or 11 required for PySpark, with `JAVA_HOME` properly configured)
* **Apache Spark / PySpark**

### Installation via pip:
pip install -r requirements.txt


## 📊 Scientific & Performance Visualizations

### 1. Kinematic & Photometric Verification

Comparing distributed clustering algorithms (KMeans vs DBSCAN) on real Gaia DR3 data for the Pleiades cluster. DBSCAN excels at noise rejection, while KMeans partitions the entire dataset.

* **Color-Magnitude Diagram (CMD):** Confirms the identified members form a clear **Main Sequence** evolutionary track.
* **Visual Validation:** Verified spatial distribution of Pleiades cluster members using Aladin Desktop.
* **Performance Benchmark:** Measures PySpark data cleaning execution time across different subsample ratios.

#### DBSCAN successfully identified the dense core of the Pleiades cluster (Cluster 0) and treated background stars as noise (-1).

![Kinematic & Photometric Verification](images_results/pleiades_cluster_plot.png)

#### KMeans partitioned the phase-space into 5 distinct regions. However, it forced background stars into clusters, lacking the noise detection capability of DBSCAN.
![](examples/pleiades_kmeans_plot.png)

### 2. PySpark Scalability Benchmark

## 📊 Performance Benchmark

Measures PySpark data cleaning execution time across different subsample ratios:

![PySpark Execution Time Benchmark](images_results/pyspark_performance.png)


## Visualizing Results in Aladin Desktop
Here is the processed Pleiades cluster dataset visualized over the real sky background using Aladin:

![Pleiades Cluster Aladin Visualization](images_results/aladin_pleiades.png)

---
### Results

We applied two clustering algorithms to Gaia DR3 astrometric and photometric data for the Pleiades open cluster (Melotte_22), using the same feature space (pmra, pmdec, parallax, bp_rp, phot_g_mean_mag) and the same quality filters (parallax SNR � 5). The detected members were validated against the Hunt & Reffert (2023) catalog, restricted to reference members present in our filtered dataset (461 stars).

**DBSCAN (scikit-learn, eps=0.25, min_samples=20)** isolated the kinematic core of the Pleiades as Cluster 1 (167 stars), with median motion (pmra, pmdec) = (19.76, -45.25) mas/yr and parallax = 7.37 mas, matching the known cluster signature. Against the reference catalog, DBSCAN achieved **Precision = 1.0000**, **Recall = 0.3623**, and **F1 = 0.5318** (TP = 167, FP = 0, FN = 294). The zero false-positive rate confirms that every detected member is a genuine Pleiades star, while the low recall indicates that DBSCAN recovers only the dense core and rejects the extended halo as noise.

**KMeans (PySpark MLlib, k=5)** partitioned the data into five clusters. The cluster closest to the Pleiades motion was Cluster 3 (median pmra = 19.84, pmdec = -45.35, parallax = 7.35), containing 574 stars. Against the same reference sample, KMeans achieved **Precision = 0.8031**, **Recall = 1.0000**, and **F1 = 0.8908** (TP = 461, FP = 113, FN = 0). KMeans recovers all reference members because it assigns every star to a cluster and has no noise concept, but this comes at the cost of 113 false positives (background stars with similar kinematics).

The comparison reveals a fundamental trade-off between the two paradigms: DBSCAN is conservative (high precision, low recall), isolating only the cluster core, whereas KMeans is inclusive (high recall, lower precision), absorbing background contamination. Neither algorithm is universally superior; the choice depends on whether the scientific goal is purity (DBSCAN) or completeness (KMeans). These results motivate the next step: quantifying how measurement uncertainty affects membership stability through a Monte Carlo DBSCAN approach. 

## 📖 Documentation
Detailed documentation for each component of the pipeline is available in the [docs/](docs/) directory:
* [Fetch Data](docs/fetch_data.md) - Queries Gaia DR3 using ADQL.
* [Spark Cleaner](docs/spark_cleaner.md) - PySpark data cleaning pipeline.
* [Clustering](docs/clustering.md) - DBSCAN machine learning & astrophysical plots.
* [Demo Workflow](docs/demo.md) - End-to-end execution guide.

  
## 📝 License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/tghred/gaia_pyspark_pipeline/blob/main/LICENSE) file for details.
```


```
