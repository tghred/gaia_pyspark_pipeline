---
title: 'gaia_pyspark_pipeline: A Reproducible PySpark and DBSCAN Pipeline for Gaia DR3 Open Cluster Analysis'
tags:
  - Python
  - Astronomy
  - Gaia DR3
  - PySpark
  - DBSCAN
  - Big Data
  - Open Clusters
authors:
  - name: Taghred Salah Ashry
    orcid: 0009-0006-0161-2043
    affiliation: 1
affiliations:
  - name: Independent Researcher / Data Scientist, Egypt
    index: 1
date: 30 September 2026
bibliography: paper.bib
---

# Summary

`gaia_pyspark_pipeline` is a Python package for reproducible analysis of Gaia DR3 open clusters. It combines PySpark for distributed data cleaning and benchmarking with scikit-learn's DBSCAN for density-based clustering of stars in 5D phase space. The pipeline is designed as a framework for cluster detection and membership analysis; the Pleiades (Melotte_22) is used as a benchmark case study, while the software generalizes to any sky region and cluster.

# Statement of Need

Gaia DR3 provides astrometric and photometric measurements for over 1.8 billion sources. Processing such volumes with single-node tools (e.g., pandas) becomes slow and memory-bound. Although distributed computing is available, there is a lack of open-source, reproducible tools that integrate (1) automated data retrieval via `astroquery`, (2) distributed cleaning and benchmarking with PySpark, and (3) density-based clustering (DBSCAN) for cluster membership analysis. `gaia_pyspark_pipeline` fills this gap by providing an integrated, reproducible workflow with scalability benchmarks and publication-ready diagnostics (VPD, CMD).

# Pipeline Architecture & Core Modules

The software is organized into three modular components:

1. **Astrometric Querying (`fetch_data.py`):** Interfaces with the Gaia Archive via `astroquery.gaia` using ADQL [@astropy]. It retrieves sky coordinates (ra, dec), proper motions (pmra, pmdec), parallax, and G, BP, RP photometry, with quality filters (e.g., parallax SNR ≥ 5).
2. **Distributed Data Cleaning (`spark_cleaner.py`):** Initializes a PySpark session to clean raw Parquet data. It removes unphysical negative parallaxes, missing values, and corrupted photometric records. It includes a benchmarking submodule (`benchmark_pyspark_performance`) that measures cleaning-time scaling across subsampled fractions (20%–100%).
3. **Kinematic Clustering & Validation (`clustering.py`):** Runs DBSCAN [@dbscan; @scikit-learn] on the 5D feature space (ra, dec, parallax, pmra, pmdec) to separate cluster members from field stars. It generates Vector Point Diagrams (VPD) and Color-Magnitude Diagrams (CMD) for astrophysical validation.

![Pleiades Color-Magnitude Diagram](examples/pleiades_cluster_plot.png)

# Demonstration & Scientific Verification

The pipeline was applied to a 1.0° cone search centered on the Pleiades (M45: RA = 56.75°, Dec = 24.12°). As shown in the figure, DBSCAN isolated the Pleiades kinematic core (Cluster 1; median pmra ≈ 19.8 mas/yr, pmdec ≈ −45.3 mas/yr, parallax ≈ 7.4 mas), while background stars were classified as noise or a separate cluster. The CMD confirms that the clustered stars follow the expected Main Sequence.

Validation against the Hunt & Reffert (2023) catalog [@hunt2023] (same-sample, 461 reference members present in the filtered data) yielded:

- **DBSCAN:** Precision = 1.00, Recall = 0.36, F1 = 0.53 (TP = 167, FP = 0, FN = 294).
- **KMeans (PySpark, k = 5):** Precision = 0.80, Recall = 1.00, F1 = 0.89 (TP = 461, FP = 113, FN = 0).

The comparison illustrates the trade-off between density-based (conservative, high precision) and centroid-based (inclusive, high recall) clustering. PySpark cleaning benchmarks confirmed sub-second execution for the Pleiades dataset across all scaling fractions.

# Acknowledgements

This work uses data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Data retrieval used `astroquery`; distributed processing used PySpark; clustering used scikit-learn.

# References

- Astropy Collaboration et al. (2022). *The Astropy Project: Sustaining and Growing a Community-oriented Open-source Project*. ApJ, 935, 167.
- Ester, M., Kriegel, H.-P., Sander, J., & Xu, X. (1996). *A density-based algorithm for discovering clusters in large spatial databases with noise*. KDD-96.
- Hunt, E. L., & Reffert, S. (2023). *Improving the open cluster census. II. An all-sky cluster catalogue with Gaia DR3*. A&A, 673, A114.
- Pedregosa, F. et al. (2011). *Scikit-learn: Machine Learning in Python*. JMLR, 12, 2825–2830.
- Zaharia, M. et al. (2016). *Apache Spark: A Unified Engine for Big Data Processing*. Communications of the ACM, 59(11), 56–65.