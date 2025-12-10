# Mental Health Prediction Project: Predicting Psychological Distress Using NHIS 2024 Data

**Author:** Surbhi Kapoor  
**Date:** December 2025  
**Course:** Machine Learning (Fall 2025)

---

## Project Overview

This project develops a machine learning model to predict psychological distress among adults in the United States using demographic, behavioral, social, and health-related features from the 2024 National Health Interview Survey (NHIS). The analysis focuses on identifying individuals at risk for psychological distress (defined as K6 score ≥ 5) to support early intervention and preventative mental healthcare.

### Research Question

**Can a machine learning model using baseline demographic, behavioral, and social factors predict psychological distress (K6 ≥ 5) with ≥70% accuracy, and identify the most important modifiable risk factors for early intervention?**

### Key Results

- **Final Model:** CatBoost Classifier
- **Overall Accuracy:** 88.0% (exceeds ≥70% target)
- **Recall (Sensitivity):** 82.8% for at-risk individuals (highest among all models tested)
- **ROC-AUC:** 92.7%
- **F1-Score:** 72.0% for at-risk class
- **Dataset:** 31,813 sample adults with 368 features after preprocessing
- **Class Imbalance:** 3.7:1 ratio (not at-risk : at-risk)

### Top Predictors

The model identified the following as the most influential predictors of psychological distress:

1. **Social and Emotional Factors:** Loneliness, life satisfaction, social support
2. **Sleep and Fatigue:** Frequency of fatigue, difficulty falling asleep, feeling rested
3. **Cognitive and Functional:** Cognitive memory difficulty, difficulty with social activities
4. **Economic Stress:** Worry about medical bills, general health status

---

## Repository Structure

```
project_kapoor/
│
├── README.md                          # This file - project overview and documentation
│
├── data/                              # Data directory
│   ├── raw/                           # Raw, unprocessed data files
│   │   ├── adult24.csv                # Primary dataset: 2024 NHIS Sample Adult File
│   │   └── National_Health_Interview_Survey_(NHIS)_-_Mental_Health_Indicators_20251003.csv
│   │
│   └── clean/                         # Processed/cleaned data files
│       └── nhis_variable_dictionary.json  # Variable code to readable name mappings
│
├── src/                               # Source code and milestone notebooks
│   └── milestone-notebooks/           # Individual milestone work
│       ├── milestone-01-hypothesis/
│       │   └── Milestone-01-Hypothesis.docx
│       │
│       ├── milestone-02-eda/
│       │   ├── Milestone-02-EDA.ipynb
│       │   └── Appendix-EDA-TotalsSurveyQ8.ipynb
│       │
│       ├── milestone-03-machine-learning/
│       │   ├── Milestone-03-Machine-Learning.ipynb
│       │   └── Appendix-Variable-n_classes.ipynb
│       │
│       └── milestone-04-process/
│           └── Milestone-04-Process-Notebook.ipynb
│
└── results/                           # Analysis results and outputs
    ├── process_notebook.ipynb         # Final consolidated analysis notebook
    │
    ├── figures/                        # Visualization outputs
    │   ├── k6_score_distribution.png
    │   ├── demographic_distributions.png
    │   ├── correlation_analysis.png
    │   ├── correlation_heatmap.png
    │   ├── feature_distributions_by_class.png
    │   ├── confusion_matrix.png
    │   ├── roc_curve.png
    │   ├── precision_recall_curve.png
    │   ├── feature_importance.png
    │   └── [additional SHAP and analysis plots]
    │
    ├── metrics/                       # Model performance metrics
    │   └── model_comparison_full_metrics.csv
    │
    ├── catboost_info/                 # CatBoost training logs and metadata
    │
    └── nhis_full_codebook_extractor.py  # Utility script for variable dictionary creation
```

---

## Dataset

### Primary Dataset: `adult24.csv`

- **Source:** 2024 National Health Interview Survey (NHIS) Sample Adult File
- **Provider:** National Center for Health Statistics (NCHS), Centers for Disease Control and Prevention (CDC)
- **Original Size:** 32,629 sample adults, 630 variables
- **Final Size:** 31,813 observations (after removing incomplete K6 records), 368 features
- **Access:** Public use file available from [CDC FTP Server](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHIS/2024/)

### Key Variables

- **Demographics:** Age, sex, race, ethnicity, education, marital status, region
- **Economic:** Income, poverty ratio, employment status
- **Healthcare Access:** Insurance coverage, medical delays, bill payment worries
- **Behavioral:** Smoking, alcohol use, physical activity
- **Health Status:** Sleep quality, fatigue, cognitive difficulty, sensory difficulty
- **Social:** Loneliness, life satisfaction, social support
- **Target Variable:** K6 Psychological Distress Scale (constructed from 6 component questions)

---

## Methodology

### 1. Data Preprocessing

- **Missing Data Handling:** Converted NHIS-specific missing codes (7, 8, 9, etc.) to NaN
- **High Missingness Removal:** Dropped variables with >70% missingness
- **Imputation:** Median imputation for numeric features, mode imputation for categorical features
- **K6 Scale Construction:** Built from 6 component questions (SAD_A, NERVOUS_A, RESTLESS_A, HOPELESS_A, EFFORT_A, WORTHLESS_A)
- **Target Creation:** Binary classification (K6 ≥ 5 = at-risk, K6 < 5 = not at-risk)

### 2. Feature Engineering

- **Categorical Encoding:** Ordinal encoding for ordered variables, one-hot encoding for nominal variables
- **Feature Scaling:** StandardScaler for numerical features
- **Data Leakage Prevention:** Excluded K6 component variables and administrative variables from feature set

### 3. Model Development

**Models Evaluated:**
- Logistic Regression (baseline)
- Random Forest
- Gradient Boosting
- XGBoost
- CatBoost (final model)

**Evaluation Metrics:**
- Accuracy, Balanced Accuracy
- ROC-AUC
- Precision, Recall, F1-Score
- Confusion Matrix

**Model Selection Rationale:**
CatBoost was selected as the final model due to:
- Highest recall (82.8%) for at-risk individuals - critical for clinical screening
- Superior handling of categorical variables
- Robust performance on imbalanced data
- Strong overall discrimination (ROC-AUC = 92.7%)

### 4. Model Interpretability

- Feature importance analysis using CatBoost's built-in importance scores
- Top predictors identified with English-readable variable names
- Visualizations of key relationships and model performance

---

## Key Findings

1. **Model Performance:** CatBoost achieved 88.0% accuracy and 82.8% recall, successfully identifying the majority of at-risk individuals while maintaining acceptable precision.

2. **Risk Factors:** Social and emotional factors (loneliness, life satisfaction) are the strongest predictors, followed by sleep/fatigue indicators and cognitive difficulties.

3. **Demographic Patterns:** 
   - Age shows a U-shaped relationship with distress (young adults and older adults at higher risk)
   - Education level is inversely related to distress risk
   - Females show higher prevalence of at-risk status than males

4. **Clinical Relevance:** The model identifies modifiable risk factors (social support, lifestyle, healthcare access) that can be targeted for early intervention programs.

---

## Getting Started

### Prerequisites

- Python 3.8+
- Jupyter Notebook
- Required packages: pandas, numpy, matplotlib, seaborn, scikit-learn, catboost

### Running the Analysis

1. **Navigate to the results directory:**
   ```bash
   cd results
   ```

2. **Open the process notebook:**
   ```bash
   jupyter notebook process_notebook.ipynb
   ```

3. **Run all cells** to reproduce the analysis from data loading through model evaluation.

### Data Access

The primary dataset (`adult24.csv`) should be placed in `data/raw/` before running the notebook. The dataset can be downloaded from the [CDC NHIS website](https://www.cdc.gov/nchs/nhis/data-questionnaires-documentation.htm).

---

## File Descriptions

### Main Analysis Notebook

- **`results/process_notebook.ipynb`**: Consolidated final analysis notebook containing:
  - Data loading and preprocessing
  - Exploratory data analysis (EDA)
  - Feature engineering and encoding
  - Model training and evaluation
  - Feature importance analysis
  - All visualizations

### Milestone Notebooks

- **Milestone 1**: Hypothesis and research question formulation
- **Milestone 2**: Exploratory data analysis with demographic breakdowns and correlation analysis
- **Milestone 3**: Machine learning model development and comparison
- **Milestone 4**: Process notebook development and model refinement

### Supporting Files

- **`data/clean/nhis_variable_dictionary.json`**: Maps NHIS variable codes to human-readable descriptions
- **`results/nhis_full_codebook_extractor.py`**: Utility script for creating the variable dictionary
- **`results/metrics/model_comparison_full_metrics.csv`**: Detailed performance metrics for all models tested
- **`results/figures/`**: All visualization outputs (PNG format, 300 DPI)

---

## References

1. Kessler, R. C., et al. (2003). Screening for serious mental illness in the general population. *Archives of General Psychiatry*, 60(2), 184-189.

2. Prochaska, J. J., et al. (2012). Validity study of the K6 scale as a measure of moderate mental distress based on mental health treatment need and utilization. *International Journal of Methods in Psychiatric Research*, 21(2), 88-97.

3. National Center for Health Statistics. (2025). National Health Interview Survey, 2024 survey description. Centers for Disease Control and Prevention.

4. **Dataset:** https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHIS/2024/

5. **Codebook:** https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHIS/2024/adult-codebook.pdf

---

## License

This project is for educational purposes as part of a Machine Learning course. The NHIS dataset is publicly available from the CDC and subject to their terms of use.

---

## Contact

For questions about this project, please contact the author or refer to the milestone notebooks for detailed implementation notes.

