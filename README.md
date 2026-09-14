<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:16a34a,50:0ea5e9,100:0f172a&height=220&section=header&text=AI%20Crop%20Monitoring&fontSize=54&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Satellite%20Intelligence%20for%20Agriculture&descAlignY=55&descSize=20" width="100%"/>

<a href="#">
  <img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&weight=600&size=21&duration=2900&pause=800&color=22C55E&center=true&vCenter=true&multiline=true&repeat=true&width=760&height=90&lines=Sentinel-2+%2B+Machine+Learning;From+Raw+Pixels+to+Field-Level+Intelligence;NDVI+%C2%B7+EVI+%C2%B7+SAVI+%C2%B7+NDMI+%C2%B7+NDWI;Detecting+Crop+Stress+From+Space+%F0%9F%9B%B0%EF%B8%8F" alt="Typing SVG" />
</a>

<br/>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Sentinel--2-Remote%20Sensing-16a34a?style=for-the-badge&logo=cesium&logoColor=white" />
  <img src="https://img.shields.io/badge/Rasterio-Geospatial-0ea5e9?style=for-the-badge" />
  <img src="https://img.shields.io/badge/scikit--learn-Random%20Forest-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/LSTM-Temporal%20ML-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" />
  <img src="https://img.shields.io/badge/QGIS-Field%20Mapping-589632?style=for-the-badge&logo=qgis&logoColor=white" />
</p>

<p>
  <img src="https://img.shields.io/badge/status-active%20research%20prototype-16a34a" />
  <img src="https://img.shields.io/github/stars/your-username/Ai-Crop-Monitoring?style=social" />
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" />
</p>

</div>

<p align="center">
  <strong>An AI-powered satellite-based crop monitoring system</strong> that turns freely available Sentinel-2 imagery into field-level agricultural intelligence — vegetation health, crop condition, and early stress signals, without a single farm visit.
</p>

---

## 📑 Table of Contents

- [Problem Statement](#-problem-statement)
- [The Solution](#-the-solution)
- [Why Sentinel-2](#️-why-sentinel-2)
- [Core Architecture](#-core-architecture)
- [What's Been Implemented](#-whats-been-implemented)
  - [Sentinel-2 Data Processing](#1-sentinel-2-data-processing)
  - [Multispectral Band Processing](#2-multispectral-band-processing)
  - [Satellite Image Visualization](#-3-satellite-image-visualization)
  - [Vegetation Index Engineering](#-4-vegetation-index-engineering)
  - [Exploratory Data Analysis](#-5-exploratory-data-analysis)
  - [NDVI-Based Vegetation Classification](#️-6-ndvi-based-vegetation-classification)
  - [Machine Learning Experiments](#-7-machine-learning-experiments)
- [Model Evaluation](#-model-evaluation)
- [The Ground Truth Challenge](#️-the-ground-truth-challenge)
- [Field-Level Ground Truth Workflow](#️-field-level-ground-truth-workflow)
- [Why Field-Level Analysis Matters](#-why-field-level-analysis-matters)
- [Planned End-to-End System](#-planned-end-to-end-system)
- [Future Scope](#-future-scope)
- [Project Structure](#️-project-structure)
- [Tech Stack](#️-tech-stack)
- [Dataset Strategy](#-dataset-strategy)
- [Current Limitations](#️-current-limitations)
- [Long-Term Vision](#-long-term-vision)
- [Why This Project Matters](#-why-this-project-matters)
- [Project Status](#-project-status)
- [Key Takeaway](#-key-takeaway)

---

## ❌ Problem Statement

Agriculture depends heavily on timely information about crop health — but a farmer or agency might be responsible for hundreds of fields across a region, and manually inspecting every single one is slow, expensive, and simply doesn't scale.

Crop stress from water shortage, disease, poor soil, or nutrient deficiency often isn't visible from the ground until real damage has already occurred. Traditional monitoring hits the same walls again and again:

- Manual field inspection doesn't scale
- Large agricultural regions are hard to monitor frequently
- Crop health can shift dramatically between visits
- Early-stage stress is difficult to spot visually
- Field surveys are expensive
- Different crops respond differently to the same conditions
- Raw satellite imagery holds far more signal than a simple RGB photo ever could

**The core question this project explores:**

> Can satellite imagery + vegetation indices + machine learning automatically understand what's happening inside agricultural fields?

---

## 💡 The Solution

The system combines **Sentinel-2 satellite imagery, spectral analysis, vegetation indices, field-level ground truth, and machine learning** into a single agricultural monitoring pipeline — treating a satellite image not as a photograph, but as a dense grid of spectral measurements.

| Band | What it reveals |
|---|---|
| 🔴 Red | Vegetation absorption behavior |
| 🌲 Near Infrared (NIR) | Vegetation structure |
| 🟢 Green | Chlorophyll-related signals |
| 💧 SWIR | Moisture & vegetation-water relationships |

These bands combine into scientifically meaningful **vegetation indices** — the foundation everything else is built on:

```mermaid
flowchart LR
    A[Satellite Image] --> B[Spectral Bands]
    B --> C[Vegetation Indices]
    C --> D[Field-Level Features]
    D --> E[Machine Learning]
    E --> F[Crop / Vegetation Intelligence]
    F --> G[Monitoring & Decision Support]
```

---

## 🛰️ Why Sentinel-2?

- Free and open satellite data
- True multispectral observations, not just RGB
- 10 m resolution for the most important bands
- Regular revisit capability over the same area
- Large geographic coverage
- Zero dependency on expensive commercial imagery

---

## 🧠 Core Architecture

```mermaid
flowchart TB
    A["🛰️ Sentinel-2 Data"] --> B["Data Preprocessing<br/>Band extraction · Resampling · AOI cropping · Quality handling"]
    B --> C["Spectral Features<br/>NDVI · EVI · SAVI · GNDVI · NDWI · NDMI"]
    C --> D["Field-Level Dataset<br/>Field boundaries · Crop labels · Spectral statistics"]
    D --> E["Machine Learning<br/>Random Forest · LSTM / Temporal ML · Feature analysis"]
    E --> F["Crop Intelligence<br/>Classification · Health monitoring · Stress detection"]
```

---

## 🔬 What's Been Implemented

This project has already moved past the idea stage. What follows is the actual data processing, feature engineering, exploratory analysis, and initial ML foundation built so far.

### 1. Sentinel-2 Data Processing

A complete, programmatic workflow for Sentinel-2 Level-2A data — no manual steps required:

`SAFE products` · `granule discovery` · `band discovery` · `JP2 raster reading` · `spatial metadata` · `CRS handling` · `raster dimensions` · `resolution management` · `band extraction` · `AOI-based clipping` · `GeoTIFF generation`

### 2. Multispectral Band Processing

| Band | Description | Resolution |
|---|---|---|
| B02 | Blue | 10 m |
| B03 | Green | 10 m |
| B04 | Red | 10 m |
| B08 | Near Infrared | 10 m |
| B11 | Short Wave Infrared | 20 m |

All bands are aligned into a common spatial framework where required.

### 🎨 3. Satellite Image Visualization

**True Color** — approximately natural color:
```text
R = B04   G = B03   B = B02
```

**False Color** — makes vegetation dramatically easier to distinguish:
```text
R = B08 (NIR)   G = B04 (Red)   B = B03 (Green)
```

Used for understanding the study area, identifying agricultural regions, inspecting field patterns, drawing ground-truth boundaries, and debugging preprocessing output.

### 🌿 4. Vegetation Index Engineering

Six vegetation indices, implemented and statistically analyzed on real study-area data:

<details open>
<summary><strong>NDVI — Normalized Difference Vegetation Index</strong></summary>
<br/>

Contrast between NIR and Red reflectance — the standard indicator of vegetation presence and vigor.

```text
NDVI = (NIR - Red) / (NIR + Red)
```

| Min | Max | Mean | Std |
|---:|---:|---:|---:|
| -0.461 | 1.000 | 0.099 | 0.109 |

</details>

<details>
<summary><strong>GNDVI — Green Normalized Difference Vegetation Index</strong></summary>
<br/>

Uses Green instead of Red for additional vegetation information.

| Min | Max | Mean | Median | Std |
|---:|---:|---:|---:|---:|
| ≈ -0.47 | ≈ 0.70 | 0.128 | 0.145 | 0.121 |

</details>

<details>
<summary><strong>SAVI — Soil Adjusted Vegetation Index</strong></summary>
<br/>

Adds a soil-adjustment factor — useful where sparse vegetation cover means exposed soil dominates reflectance.

| Min | Max | Mean | Median | Std |
|---:|---:|---:|---:|---:|
| ≈ -0.69 | 1.00 | 0.148 | 0.128 | 0.163 |

</details>

<details>
<summary><strong>EVI — Enhanced Vegetation Index</strong></summary>
<br/>

Provides an additional vegetation signal that behaves differently from NDVI in dense vegetation and variable atmospheric conditions.

| Min | Max | Mean | Median | Std |
|---:|---:|---:|---:|---:|
| -1.00 | 1.00 | 0.325 | ≈ 0.30 | ≈ 0.44 |

The spread here is exactly why preprocessing and masking matter — extreme values often come from non-vegetated pixels, background, clouds, or invalid observations rather than real signal.

</details>

<details>
<summary><strong>NDWI — Normalized Difference Water Index</strong></summary>
<br/>

Captures water and moisture-related conditions.

| Min | Max | Mean | Median | Std |
|---:|---:|---:|---:|---:|
| ≈ -0.697 | ≈ 0.470 | -0.128 | -0.145 | 0.121 |

</details>

<details>
<summary><strong>NDMI — Normalized Difference Moisture Index</strong></summary>
<br/>

Captures vegetation and canopy moisture-related information.

| Min | Max | Mean | Median | Std |
|---:|---:|---:|---:|---:|
| -1.000 | ≈ 0.507 | -0.022 | ≈ -0.0004 | 0.066 |

</details>

### 📊 5. Exploratory Data Analysis

Performed across both raw bands and derived indices: min/max/mean reflectance, standard deviation, index distributions, pixel histograms, spatial index maps, vegetation-class distributions, index-to-index comparisons, and visual inspection of agricultural patterns — all done *before* any model was trained, to actually understand the data first.

### 🗺️ 6. NDVI-Based Vegetation Classification

NDVI was converted into interpretable vegetation classes:

```text
0 → Water / Clouds
1 → Bare Soil
2 → Sparse Vegetation
3 → Moderate Vegetation
4 → Dense Vegetation
```

Example study-area distribution:

| Class | Approx. Area |
|---|---:|
| Water / Clouds | 3.32% |
| Bare Soil | 81.15% |
| Sparse Vegetation | 13.50% |
| Moderate Vegetation | 2.01% |
| Dense Vegetation | 0.01% |

> **This exposed an important real-world issue: agricultural satellite datasets can be heavily imbalanced.** Most pixels are soil/background — only a sliver represents dense vegetation. This directly shaped how the ML models were later evaluated.

### 🤖 7. Machine Learning Experiments

**Random Forest** — a strong, interpretable baseline for tabular spectral features, with built-in feature importance and robustness to nonlinear relationships.

**LSTM / Temporal Modeling** — explored because crop monitoring is fundamentally a *time-series* problem, not a single-snapshot one:

```text
Date 1 → Date 2 → Date 3 → Date 4 → Date 5
   ↓        ↓        ↓        ↓        ↓
        Crop spectral evolution
```

Different crops can look spectrally similar at any single point in time but follow completely different seasonal trajectories — which is exactly what temporal modeling is built to capture.

---

## 📈 Model Evaluation

Early classification experiments reached an approximate **80–85% accuracy range** under the experimental dataset and setup — but accuracy alone was never treated as sufficient. The experiments also surfaced the real effect of **class imbalance**, where some classes had far fewer observations than others.

For a production-grade system, evaluation needs to go further:

`Accuracy` · `Precision` · `Recall` · `F1-score` · `Macro F1` · `Weighted F1` · `Confusion matrix` · `Per-class performance` · `Balanced accuracy`

Special attention goes to minority crop classes — a high overall accuracy can easily hide poor performance on the smaller, still-important ones.

---

## ⚠️ The Ground Truth Challenge

The biggest lesson from this project: **satellite data itself isn't the bottleneck.** Sentinel-2 imagery is freely and abundantly available. The hard part is reliable **field-level ground truth**.

Supervised learning needs real examples:

```text
Field A → Grapes
Field B → Onion
Field C → Maize
Field D → Sugarcane
```

And getting there requires: identifying agricultural fields → drawing accurate boundaries → assigning correct crop labels → verifying correctness → collecting enough examples per class → avoiding severe imbalance. This is a genuine, non-trivial part of the system, not an afterthought.

---

## 🛰️ Field-Level Ground Truth Workflow

```mermaid
flowchart TD
    A[Sentinel-2 Image] --> B[Select AOI]
    B --> C[Crop Sentinel Data]
    C --> D[Create RGB Composite]
    D --> E[Open in QGIS]
    E --> F[Digitize Agricultural Fields]
    F --> G[Assign Crop Labels]
    G --> H[Save GeoPackage]
    H --> I[Extract Spectral Features]
    I --> J[Build ML Dataset]
```

Initial crop classes targeted: **Grapes · Onion · Sugarcane · Maize · Soybean · Fallow land** (extendable with additional land-cover classes).

---

## 🧩 Why Field-Level Analysis Matters

The system deliberately moves from **pixel-level** analysis to **field-level** intelligence. Instead of asking *"what does this pixel represent?"*, it asks *"what is happening to this field?"*

```text
Field #102
────────────────────
Crop: Onion

NDVI   → 0.61
GNDVI  → 0.58
SAVI   → 0.54
NDMI   → 0.12

Temporal trend:
Week 1 → 0.42
Week 2 → 0.51
Week 3 → 0.61
Week 4 → 0.57

Status: ⚠️ Possible vegetation decline
```

That's the actual unit of value for a real monitoring system — not a raw pixel, a field.

---

## 🚀 Planned End-to-End System

```mermaid
flowchart TB
    A[Sentinel-2] --> B[Automatic Preprocessing]
    B --> C[Field Boundary Detection]
    C --> D[Spectral Feature Extraction]
    D --> E[NDVI]
    D --> F[NDMI]
    D --> G[Other Indices]
    E & F & G --> H[Temporal Feature Generation]
    H --> I[Crop Classification Model]
    I --> J[Crop Health Monitoring]
    J --> K[Anomaly / Stress Detection]
    K --> L[Agricultural Dashboard]
    L --> M[Actionable Insights]
```

---

## 🔮 Future Scope

<details>
<summary><strong>1. Multi-Temporal Satellite Analysis</strong></summary>
<br/>

Instead of a single Sentinel-2 acquisition, collect multiple observations across a crop season to analyze germination, vegetative development, peak vegetation, senescence, and harvest timing. Temporal signatures should meaningfully improve classification accuracy.

</details>

<details>
<summary><strong>2. Automatic Field-Level Feature Extraction</strong></summary>
<br/>

Once field boundaries exist, statistics can be computed automatically per field — mean/median/std NDVI, mean NDMI/EVI/SAVI, and band-level statistics for NIR, Red, Green, and SWIR — turning millions of raw pixels into a manageable set of meaningful field observations.

</details>

<details>
<summary><strong>3. Better Ground Truth</strong></summary>
<br/>

A larger, more reliable field-level dataset unlocks more crop classes, greater geographic diversity, better class balance, more reliable validation, and stronger generalization — potentially by integrating external agricultural datasets, government records, and verified field surveys.

</details>

<details>
<summary><strong>4. Improved Crop Classification</strong></summary>
<br/>

Future models can combine spectral features (B02, B03, B04, B08, B11), vegetation indices (NDVI, GNDVI, EVI, SAVI, NDWI, NDMI), temporal features (NDVI across multiple dates), and spatial features (field area, shape, neighboring fields, texture, spatial variability) into one multimodal representation.

</details>

<details>
<summary><strong>5. Future ML Models</strong></summary>
<br/>

**Traditional ML:** Random Forest · XGBoost · LightGBM · Support Vector Machines

**Deep Learning:** LSTM · GRU · Temporal CNN · Transformer-based time-series models

**Long-term direction:** combine spatial + spectral + temporal information into a single spatiotemporal crop model for a far richer field representation.

</details>

<details>
<summary><strong>6. Crop Stress Detection</strong></summary>
<br/>

Once "normal" crop behavior is learned, the system could flag fields whose vegetation trajectory deviates meaningfully from what's expected:

```text
Healthy field:    0.30 → 0.42 → 0.55 → 0.67 → 0.72
Potential stress: 0.30 → 0.43 → 0.54 → 0.41 → 0.32   ↑ abnormal decline
```

This would support early identification of water stress, vegetation decline, possible disease impact, nutrient issues, and environmental damage — as an **early-warning signal**, not an unsupported diagnosis.

</details>

<details>
<summary><strong>7. Integration With Weather Data</strong></summary>
<br/>

Combining satellite observations with rainfall, temperature, humidity, and soil information would make it possible to distinguish between different plausible causes of a given vegetation change, rather than guessing from spectral data alone.

</details>

<details>
<summary><strong>8. Agricultural Monitoring Dashboard</strong></summary>
<br/>

The eventual product: pick a region or field, get back its current health, NDVI/NDMI/EVI values, trend direction, and risk level — visualized on a map using simple health categories:

```text
🟢 Healthy      🟡 Watch      🟠 Moderate Stress      🔴 High Stress
```

This is what turns the ML pipeline into an actual decision-support system.

</details>

---

## 🏗️ Project Structure

```text
Ai-Crop-Monitoring/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── ground_truth/
│
├── docs/
│
├── notebooks/
│   ├── phase1_raster_eda.ipynb
│   ├── phase2_ndvi.ipynb
│   ├── phase2_evi.ipynb
│   ├── phase2_savi.ipynb
│   ├── phase2_gndvi.ipynb
│   ├── phase2_ndwi_ndmi.ipynb
│   ├── phase2_feature_engineering_report.ipynb
│   └── ...
│
├── outputs/
│   ├── images/
│   ├── indices/
│   ├── maps/
│   ├── models/
│   └── reports/
│
├── src/
│   └── ai_crop_monitor/
│       ├── config.py
│       ├── paths.py
│       │
│       ├── preprocessing/
│       │   ├── read_bands.py
│       │   ├── image_processing.py
│       │   ├── resampling.py
│       │   ├── rgb.py
│       │   └── visualize.py
│       │
│       ├── features/
│       │   └── vegetation_indices.py
│       │
│       ├── models/
│       ├── visualization/
│       │
│       ├── utils/
│       │   ├── logger.py
│       │   ├── file_utils.py
│       │   └── save_raster.py
│       │
│       └── scripts/
│
├── tests/
│
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

<table>
<tr>
<td valign="top" width="50%">

**Remote Sensing**
- Sentinel-2 multispectral imagery
- Raster processing
- Vegetation indices

**Python**
- Python 3.x
- NumPy, Pandas
- Rasterio
- Matplotlib

</td>
<td valign="top" width="50%">

**Geospatial**
- QGIS
- GeoPackage / GeoTIFF
- Coordinate Reference Systems
- Spatial clipping

**Machine Learning**
- Scikit-learn / Random Forest
- LSTM & deep-learning experimentation

</td>
</tr>
</table>

**Development:** Jupyter Notebook · Git · GitHub · proper Python `src` package layout

---

## 📚 Dataset Strategy

Two complementary data sources drive the whole system:

```text
Satellite imagery  →  What the sensor observes
Ground truth        →  What is actually present
Machine learning     →  Learn the relationship between the two
```

Reliable ground truth is the piece that makes model evaluation trustworthy — not an optional extra.

---

## ⚠️ Current Limitations

This should be read as a **research/engineering foundation, not a production agricultural decision system** yet. Key areas for further development:

- Larger field-level ground-truth dataset
- Better class balance
- Multi-temporal observations
- More geographic regions
- Independent validation data
- Cloud and invalid-pixel masking
- More robust preprocessing
- Field-level feature extraction
- Better minority-class evaluation
- Broader model comparison
- Real-world validation

These are the concrete engineering and data-expansion steps toward the full monitoring system — not open questions about whether the approach works.

---

## 🎯 Long-Term Vision

The goal isn't just classifying satellite pixels — it's answering, at scale:

> **What crops are being grown, how are they developing, which fields are behaving abnormally, and where should attention be focused?**

```mermaid
flowchart TB
    A[New Satellite Image] --> B[Automated Processing]
    B --> C[Field Analysis]
    C --> D[Crop Type]
    C --> E[Crop Health]
    C --> F[Moisture]
    D & E & F --> G[Temporal Analysis]
    G --> H[Anomaly Detection]
    H --> I[Early Warning System]
    I --> J[Agricultural Decisions]
```

---

## 🌍 Why This Project Matters

Satellite-based agricultural monitoring has the potential to make agricultural intelligence genuinely accessible. Instead of physically inspecting thousands of fields, a monitoring system can point attention where it's actually needed most.

The goal isn't to replace farmers or agricultural experts — it's to give them better information:

> **Monitor more fields, more frequently, using data that's already available from space.**

---

## 📌 Project Status

The repository currently contains an implemented foundation for:

Sentinel-2 data processing · multispectral band analysis · RGB & false-color visualization · vegetation-index generation · exploratory data analysis · NDVI-based vegetation classification · initial ML experiments · model evaluation experiments · field-level ground-truth workflow · production-style Python project structure.

```text
Current Foundation
       ↓
Better Ground Truth
       ↓
Field-Level Dataset
       ↓
Multi-Temporal Features
       ↓
Improved ML Models
       ↓
Crop Monitoring
       ↓
Stress / Anomaly Detection
       ↓
Agricultural Intelligence Platform
```

### Project Philosophy

Start with real satellite data → understand it scientifically → build reliable features → validate models carefully → only then move toward automation and deployment. Each stage is designed to improve independently as better data and validation resources become available.

---

## ⭐ Key Takeaway

**AI Crop Monitoring explores how open satellite data and machine learning can turn large-scale Earth observation into field-level agricultural intelligence.**

The current work lays the foundation — from raw Sentinel-2 imagery and spectral analysis, through vegetation indices, exploratory analysis, ground-truth generation, and initial ML experiments — for a much larger crop-monitoring system still to come.

<div align="center">

<br/>

### If this project interests you, a ⭐ helps it reach more people working on agri-tech and remote sensing.

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:0ea5e9,100:16a34a&height=120&section=footer" width="100%"/>

</div>
