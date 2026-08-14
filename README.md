# 📊 Telco Customer Churn Prediction

> Predict customers at risk of churn, understand **why** they're likely to leave, and turn those insights into actionable business analysis.

**End-to-end machine learning + explainable AI + Power BI analytics project.**

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Scikit-learn](https://img.shields.io/badge/ML-Scikit--learn-orange?logo=scikit-learn)](https://scikit-learn.org/)
[![SHAP](https://img.shields.io/badge/Explainability-SHAP-red)](https://shap.readthedocs.io/)
[![Power BI](https://img.shields.io/badge/Analytics-Power%20BI-yellow?logo=powerbi)](https://powerbi.microsoft.com/)
[![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit)](https://streamlit.io/)


## 🎬 Live Demo
### 🔗 Try the App

👉 **[Launch the Streamlit App](https://telcochurn-predictor.streamlit.app/)**

### 🎬 App Demo
![Streamlit Demo](assets/streamlit_demo.gif)

### Power BI Dashboard

![Power BI Dashboard](dashboard_1.png)

![Power BI Dashboard](dashboard_2.png)



## 💡 Why This Project?

Customer churn is more than a classification problem.

A business needs to know:

- **Who** is likely to churn?
- **Why** are they at risk?
- **Which customer segments** have the highest churn?
- **How can these insights** support retention decisions?

This project combines machine learning, model explainability, and business analytics to answer those questions using the Telco customer dataset.



## 📈 Results

The final model is a **tuned Random Forest** with a classification threshold of **0.35**, selected to prioritize churn detection.

| Metric    | Overall Score |
| --------- | ---------: |
| Accuracy  |  **84.0%** |
| Precision |  **79.0%** |
| Recall    |  **83.5%** |
| F1-score  |  **80.0%** |
| ROC-AUC   |  **90.9%** |


### 🎯 Why a 0.35 Threshold?

Using a lower classification threshold increased the model's ability to identify potential churners.

**False negatives: `95 → 44`**

This trade-off prioritizes detecting customers who may churn rather than optimizing for accuracy alone.


## 🚀 What It Does

### 📊 Churn Analysis

Explores customer behavior and identifies patterns associated with churn across:

- Contract type
- Tenure
- Monthly charges
- Internet service
- Payment method
- Demographics
- Subscribed services

### 🤖 Churn Prediction

A reusable machine learning pipeline predicts whether a customer is likely to churn.

The modeling workflow includes:

- Data preprocessing
- Feature engineering
- Model comparison
- Hyperparameter tuning
- Threshold optimization
- Model evaluation
- Model versioning

### 🔎 Explainable ML

Predictions are not treated as black boxes.

The project uses:

- SHAP
- Permutation Feature Importance
- Model-based feature importance
- SHAP waterfall plots for individual predictions

### 📈 Business Dashboard

An interactive Power BI dashboard makes churn patterns easier to explore through KPIs, filters, customer segments, and visual analysis.


## 🔥 Key Insights

Some of the strongest patterns identified during analysis:

- **~43% churn** among month-to-month customers compared with **~11%** for one-year contracts and **~3%** for two-year contracts.
- **~42% churn** among fiber-optic customers.
- Customers with shorter tenure showed substantially higher churn.
- Certain combinations of contract type, tenure, payment method, and support services produced customer segments with **60%+ churn**.

📄 See the detailed analysis in [`reports/eda_findings.md`](reports/eda_findings.md).


## 🧠 Model Development

Four classification models were evaluated:

| Model | Purpose |
|---|---|
| Logistic Regression | Baseline |
| Decision Tree | Tree-based comparison |
| KNN | Distance-based comparison |
| Random Forest | Final candidate |

The final **tuned Random Forest** provided the strongest overall balance between churn recall and F1-score.

📄 Detailed evaluation: [`reports/model_evaluation.md`](reports/model_evaluation.md)

📄 Model explainability: [`reports/model_explainability.md`](reports/model_explainability.md)


## 🛠️ Tech Stack

| Area | Technologies |
|---|---|
| Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Explainability | SHAP, Permutation Importance |
| Visualization | Matplotlib, Seaborn |
| Dashboard | Power BI |
| Application | Streamlit |
| Development | Git |


## 📂 Project Structure
→ For detailed explanation of the repository structure [`file_structure.md`](file_structure.md)

## 📦 Datasets

**Source:** [`Kaggle`](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) 

* **Records:** 7,043 customers
* **Target:** `Churn` (`Yes` / `No`)
* **Type:** Tabular customer data
* **Features:** Demographics, account information, services, tenure, and billing details

Raw dataset:

```text
data/raw/telco_customers_raw.xlsx
```

Data dictionary:

```text
data/raw/data_dictionary.md
```


## ⚙️ Installation & Usage

### 1. Clone the repository

```bash
git clone https://github.com/jayantkathuria7/Telco-Customer-Churn-Analysis-PowerBI.git
cd Telco-Customer-Churn-Analysis-PowerBI
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit application

```bash
streamlit run app.py
```

### 4. Train the model

```bash
python -m src.pipelines.train
```

The training pipeline evaluates the model and stores the selected model in:

```text
models/current/
```

Previous model versions are retained in:

```text
models/archive/
```


## 📊 Power BI Dashboard

The project includes an interactive Power BI dashboard covering:

* Overall churn KPIs
* Churn by contract
* Churn by tenure
* Churn by monthly charges
* Churn by internet service
* Churn by payment method
* Demographic analysis
* Service usage
* Customer segmentation

Power BI report:

```text
telco_churn.pbix
```


## 📚 Documentation

For readers interested in the implementation details:

| Document                                                     | Description                           |
| ------------------------------------------------------------ | ------------------------------------- |
| [`eda_findings.md`](reports/eda_findings.md)                 | Detailed exploratory analysis         |
| [`model_evaluation.md`](reports/model_evaluation.md)         | Model comparison and evaluation       |
| [`model_explainability.md`](reports/model_explainability.md) | SHAP and feature importance analysis  |
| [`file_structure.md`](file_structure.md)                     | Repository structure and organization |
| [`data_dictionary.md`](data/raw/data_dictionary.md)          | Dataset feature definitions           |


## 🔮 Future Improvements

Potential next steps:

* Automated model validation
* Experiment tracking
* Automated model retraining
* SQL-based data pipelines
* Model and data drift monitoring
* Churn cost / retention impact analysis


## 👨‍💻 Author

### Jayant Kathuria

**Data Science & Machine Learning | Analytics | NLP | AI**

[LinkedIn](https://www.linkedin.com/in/jayantkathuria7/) • [GitHub](https://github.com/jayantkathuria7)

---

⭐ If you found this project useful, consider giving the repository a star.