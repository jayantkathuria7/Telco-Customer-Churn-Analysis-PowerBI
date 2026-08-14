# Customer Churn — EDA Findings
This document summarizes the key findings from the exploratory data analysis performed on the Telco customer dataset.
The goal of the analysis was to understand which customer, account, and service characteristics are associated with churn and identify patterns that could inform feature engineering, model development, and business decisions.

## 1. Dataset Overview

- Total customers: 7,043
- Total features: 23
- Target variable: Churn
- Churn rate: 26.54%

The dataset contains customer demographics, subscribed (internet and online security) services, account information, and billing details.

## 2. Target Variable Analysis
The target variable in this dataset is `Churn`, which indicates whether a customer has discontinued the company's service. It is a binary categorical variable with two possible values:
- **Yes** – The customer has churned.
- **No** – The customer has been retained.

### Class Distribution

Finding:
- The dataset is imbalanced, with churned customers representing approximately 26.5% of the data.
- Accuracy alone may not be a reliable evaluation metric due to class imbalance.

Implication:
- Model evaluation should focus on metrics such as precision, recall, F1-score, and ROC-AUC.   
![Class Distribuition](figures/eda/class_distribution.jpg)
---

## 3. Feature-wise Analysis

### 3.1 Demographic Columns
***Observation:***
- the churn rate among both the the genders is approximately the same
- customer being a senior citizen has a higher churn rate (~42%)
- customers with either no partner or no dependents have high chances of churning compared to those with a partner or dependent

![Demographic Features Analysis](figures/eda/demographic_features_distribution.png)

### 3.2 Account Columns
***Observation:***
- customers opting for month-to-month type of contract has a very high churn rate rather than customers opting for long term contracts (one year or two year)
- customers using paperless billings shows nearly double the churn rate compared to those not using paperless billing
- customers opting for payment method as electronic has surprisingly higher churn rate (~45.2%) compared with an average of ~17% in other payment methods 

***Business Insight***
- encouraging long term contracts may increase retention
- checking for any issue with the electronic check payment flow
- Paperless billing may be associated with customer segments that are inherently more likely to churn and should be examined further.
![Account Features Analysis](figures/eda/account_features_distribution.png)

### 3.3 internet_users
***Observation:***
- customers with a fibre optics connections shows a higher churn rate (~41.8%) compared to 18.9% of the DSL connection users
- for most add-on services (such as Online Security, Tech Support, Device Protection, and Online Backup), customers who have not subscribed to the service show higher churn rates than those who have.
- churn rates for customers with and without `streaming_tv` and `streaming_movie` are relatively similar, indicating very little influence of these services on the customer retention

***Business Insight:***
- Fibre optics connection is associated with higher churn rates and should be examined further for any issue in the service and user experience
- add-on services may contribute to customer retention and could be promoted to at-risk customers
- streaming services alone do not appear to be major influence on customers churning
![Internet Features Analysis](figures/eda/internet_users_features_distribution.png)


### 3.4 Numerical Columns
***Observation:***
- customers having tenure less then 15 months has high chances of churning
- customers with monthly charges ranging from 70-110 units has a higher chance of churning compared to others 

***Business Insight***
- encouraging longer tenure benefits to increase retention
![Numerical Features Analysis](figures/eda/numerical_features_distribution.png)

### 4. EDA Summary
The exploratory data analysis identified several customer and service characteristics associated with churn. While demographic factors such as senior citizen status, partner status, and dependents showed some relationship with customer attrition, account-related and service-related features exhibited a much stronger association with churn.
Among all the variables analyzed, contract type, payment method, internet service type, tenure, and monthly charges emerged as the most influential factors. In contrast, variables such as gender and streaming services showed little or no meaningful relationship with customer churn.
Overall, the EDA provides a clear understanding of the factors associated with customer attrition and establishes a strong foundation for feature selection, preprocessing, and predictive model development in the subsequent stages of the project.

## 📚 Related Documentation

* [Model Explainability](model_explainability.md)
* [Model Evaluation](model_evaluation.md)
* [Project README](../README.md)