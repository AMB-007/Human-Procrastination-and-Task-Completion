<div align="center">

# ⚡ Task Completion AI — Human Procrastination Predictor

**End-to-end Machine Learning classification & interactive Streamlit behavioral intelligence suite predicting task completion across 615,671 cleaned behavioral and cognitive records.**

<p>
  <img src="https://img.shields.io/badge/Dataset-615%2C671%20Records-0EA5E9?style=for-the-badge&logo=databricks&logoColor=white" alt="Dataset Size" />
  <img src="https://img.shields.io/badge/Peak%20Accuracy-~87%25-10B981?style=for-the-badge&logo=checkmarx&logoColor=white" alt="Accuracy" />
  <img src="https://img.shields.io/badge/Models-4%20Classifiers-6366F1?style=for-the-badge&logo=openai&logoColor=white" alt="Models" />
  <img src="https://img.shields.io/badge/UI-Obsidian%20%26%20Indigo-4F46E5?style=for-the-badge&logo=streamlit&logoColor=white" alt="UI Theme" />
</p>

<p>
  <a href="https://github.com/AMB-007/MacHInE-LeArNing-ProJEcT">
    <img src="https://img.shields.io/badge/GitHub-MacHInE--LeArNing--ProJEcT-181717?style=flat-square&logo=github" alt="Repository" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/scikit--learn-ML%20Pipeline-F7931E?style=flat-square&logo=scikit-learn&logoColor=white" alt="Scikit-Learn" />
</p>

</div>

---

## 🛠️ Tech Stack & Core Skills

### Core Technologies & Libraries
<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Jupyter%20Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter Notebook" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly" />
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white" alt="Matplotlib" />
  <img src="https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge&logo=python&logoColor=white" alt="Seaborn" />
  <img src="https://img.shields.io/badge/Joblib-Serialization-6366F1?style=for-the-badge" alt="Joblib" />
  <img src="https://img.shields.io/badge/CSS3%20%2F%20JS-Custom%20UI-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3 & JS" />
</p>

### Machine Learning & Data Science Skills Demonstrated
<p>
  <img src="https://img.shields.io/badge/Data%20Cleaning%20%26%20Regex-0284C7?style=flat-square" alt="Data Cleaning" />
  <img src="https://img.shields.io/badge/Missing%20Value%20Imputation-0D9488?style=flat-square" alt="Imputation" />
  <img src="https://img.shields.io/badge/Exploratory%20Data%20Analysis-7C3AED?style=flat-square" alt="EDA" />
  <img src="https://img.shields.io/badge/Correlation%20Analysis-DB2777?style=flat-square" alt="Correlation Analysis" />
  <img src="https://img.shields.io/badge/Ordinal%20%26%20One--Hot%20Encoding-EA580C?style=flat-square" alt="Feature Encoding" />
  <img src="https://img.shields.io/badge/StandardScaler%20Normalization-CA8A04?style=flat-square" alt="Feature Scaling" />
  <img src="https://img.shields.io/badge/Stratified%20Train--Test%20Split-2563EB?style=flat-square" alt="Train Test Split" />
  <img src="https://img.shields.io/badge/Binary%20Classification-059669?style=flat-square" alt="Binary Classification" />
  <img src="https://img.shields.io/badge/Model%20Benchmarking-4F46E5?style=flat-square" alt="Model Benchmarking" />
  <img src="https://img.shields.io/badge/Interactive%20ML%20Deployment-DC2626?style=flat-square" alt="ML Deployment" />
</p>

| Skill Area | Implemented Techniques |
| :--- | :--- |
| **Data Wrangling & Cleaning** | Deduplication (`627,866` → `615,671`), 8-column pruning, regex unit stripping (`hrs`, `mins`), European comma-to-decimal normalization, `errors='coerce'` numeric conversion |
| **Imputation & Feature Engineering** | Skewed numeric median imputation, categorical mode imputation, Ordinal Encoding (`Task_Priority`: `0`–`3`), One-Hot Encoding (`drop_first=True`), `StandardScaler` normalization |
| **Exploratory Data Analysis** | Full-dataset profiling across `Profile`, `Life_Event_Context`, `Task_Priority`, `Mood_Label`, `Task_Type`, `Distraction_Type`, and 15-feature Pearson Correlation Matrix |
| **Supervised Classification** | 70/30 Stratified split (`430,969` train / `184,702` test), benchmarking **Random Forest**, **Decision Tree**, **Gaussian Naive Bayes**, and **KNN** via Accuracy, Precision, Recall & F1-Score |
| **Frontend & Deployment** | Multi-tab **Streamlit** SaaS dashboard (`Obsidian & Electric Indigo` dark theme), dark-mode **Plotly** visualizations, session-state cached prediction trigger, CSS/JS click-only dropdowns |

---

## 📌 Project Overview

**Task Completion AI** predicts whether an individual will complete or abandon a task (`Is_Completed`: `1` vs. `0`) using physiological recovery metrics (`Sleep_Hours`, `Fatigue_Level`, `Energy_Level`, `State_Sleep_Debt`), cognitive/emotional factors (`Focus_Level`, `Motivation`, `Stress_Level`, `State_Burnout`, `Mood_Label`), and task context (`Profile`, `Task_Priority`, `Task_Type`, `Distraction_Type`, `Procrastination_Mins`).

### End-to-End Architecture

```mermaid
flowchart LR
    A["Raw CSV (627,866 rows x 29 cols)"] --> B["Deduplicate & Drop 8 Cols (615,671 x 21)"]
    B --> C["Regex Clean & Impute (Median / Mode)"]
    C --> D["Ordinal + One-Hot Encoding"]
    D --> E["Stratified Split (70/30) & StandardScaler"]
    E --> F["4 Classifiers (RF, DT, GNB, KNN)"]
    F --> G["Joblib Artifacts + Streamlit UI"]
```

---

## 🔍 Key Insights from Full-Dataset EDA (`615,671` Records)

Computed directly on the cleaned dataset in `machine_learning.ipynb` (Cells 29–42):

### Drivers of Task Completion (`Is_Completed` Pearson Correlation)
* 🟢 **Strongest Positive Drivers**: `Focus_Level` (**+0.52**), Prior `Satisfaction` (**+0.45**), `Motivation` (**+0.41**), `Energy_Level` (**+0.33**), `Sleep_Hours` (**+0.11**)
* 🔴 **Strongest Negative Drivers**: `State_Burnout` (**-0.40**), `Fatigue_Level` (**-0.35**), `State_Sleep_Debt` (**-0.30**), `Procrastination_Mins` (**-0.27**), `Distraction_Duration_Mins` (**-0.23**)
* ⚪ **Low Linear Impact**: `Task_Difficulty` (**-0.06**), `Est_Duration_Mins` (**-0.00**)

### Dataset Breakdown
* **Target Distribution (`184,702` test split)**: `~74.2%` Incomplete (`0`) vs. `~25.8%` Completed (`1`)
* **User Profiles**: `Student` (`162,826`), `Perfectionist` (`122,070`), `Disciplined` (`113,920`), `Chronic Procrastinator` (`112,659`), `Busy Worker` (`104,196`)
* **Top Mood & Context**: `Stressed` (`407,143`) accounts for the largest mood group; `Normal Routine` (`449,543` / `73.0%`) dominates life contexts

---

## 📊 Model Performance Benchmark

Evaluated on the stratified holdout split in the notebook (`184,702` test samples) and packaged into the Streamlit app:

| Model | Notebook Accuracy (Cell 59) | Deployed Bundle Accuracy | Deployed Weighted F1 | Key Configuration |
| :--- | :---: | :---: | :---: | :--- |
| **Random Forest Classifier** | **86.93%** | 86.65% | 85.70% | `n_estimators=50`, `max_depth=10` |
| **Decision Tree Classifier** | 86.47% | **87.29%** | **86.73%** | `max_depth=6` (NB) / `max_depth=8` (Deployed) |
| **Gaussian Naive Bayes** | 81.92% | 81.93% | 80.60% | `GaussianNB()` probabilistic baseline |
| **K-Nearest Neighbors (KNN)** | 83.00% | 80.76% | 79.91% | `n_neighbors=5`, Euclidean distance |

---

## 🖥️ Streamlit Application Interface

The Streamlit dashboard (`app.py`) uses an **Obsidian & Electric Indigo** theme (`.streamlit/config.toml`) with a 4-tab floating navigation bar:

1. **🎯 Real-Time Predictor**: Switch dynamically across all 4 classifiers, load quick scenario presets (`Standard Student`, `High Focus Flow`, `Severe Burnout Crisis`), adjust inputs via sliders and zero-typing click-only dropdowns, and run button-triggered cached predictions with probability bar gauges.
2. **📊 Model Benchmark**: Interactive comparison table, Notebook Cell 60 accuracy bar chart, and Gini feature importance ranking.
3. **📁 Dataset & EDA (Notebook)**: Full `615,671`-record categorical charts (Profile, Life Event, Task Priority, Mood, Task Type, Distraction) and interactive 15-feature correlation heatmap.
4. **🔬 Data Pipeline & Architecture**: 7-stage transformation summary and searchable 5,000-row sample dataset explorer.

---

## 📂 Repository Structure

```text
MacHInE-LeArNing-ProJEcT/
├── .streamlit/
│   └── config.toml            # Obsidian & Electric Indigo dark theme configuration
├── app.py                     # Streamlit dashboard application (4-tab UI & inference)
├── machine_learning.ipynb     # Full data cleaning, EDA, encoding, training & evaluation notebook
├── all_models.joblib          # Serialized bundle of all 4 trained classification models
├── model.joblib               # Standalone Random Forest model artifact
├── scaler.joblib              # Fitted StandardScaler artifact
├── features.joblib            # Encoded feature column schema
├── eda_data.joblib            # Precomputed 615,671-record EDA counts & correlation matrix
├── sample_dataset.csv         # 5,000-row cleaned sample dataset for UI preview
└── README.md                  # Project documentation
```

> **Note on `Human_Procrastination.csv`**: The raw dataset (`114.6 MB` / `627,866` rows) exceeds GitHub's 100 MB standard file limit and is excluded from standard commits unless tracked via Git LFS. The Streamlit app runs out of the box using the serialized artifacts and `sample_dataset.csv`.

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/AMB-007/MacHInE-LeArNing-ProJEcT.git
cd MacHInE-LeArNing-ProJEcT
```

### 2. Install Dependencies
```bash
pip install streamlit pandas numpy scikit-learn plotly joblib
```

### 3. Launch the Streamlit Dashboard
```bash
streamlit run app.py
```
Open **`http://localhost:8501`** in your browser.

---

<div align="center">
  Built by <a href="https://github.com/AMB-007"><strong>AMB-007</strong></a>
</div>
