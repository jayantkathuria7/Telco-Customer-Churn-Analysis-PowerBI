# Model Explainability

The final churn prediction model is a **tuned Random Forest**. Model explainability was used to understand which features contribute to churn predictions at both the **global** and **individual customer** levels.

Three global feature-importance techniques were used:

* **SHAP Feature Importance**
* **Random Forest Model-Based Importance**
* **Permutation Feature Importance**

The rankings from all three methods were also compared to identify features that consistently contributed to the model's predictions.

Finally, a **local SHAP explanation** was generated for an individual customer to understand why the model produced a specific prediction.

---

## 🔎 Why Explainability Matters

A churn prediction is more useful when the business can understand **why** a customer is considered likely to churn.

Instead of only producing a prediction such as:

```text
Churn Probability: XX%
Prediction: Churn
```

an explainable model can identify the customer characteristics that contributed to that prediction.

This helps connect machine learning predictions with customer behavior and potential retention strategies.

> **Note:** Feature importance describes the model's behavior and should not be interpreted as proof of causation.

---

# 1. SHAP Analysis

**SHAP (SHapley Additive exPlanations)** was used to understand how individual features contribute to the model output.

The SHAP summary plot provides two important pieces of information:

* **Magnitude** — how strongly a feature contributes to predictions across customers.
* **Direction** — whether a feature pushes the prediction toward or away from the explained class.

### SHAP Summary Plot

![SHAP Summary Plot](figures/explainability/shap_summary_plot.png)

### How to Read the Plot

* Features are ordered by their overall SHAP importance.
* Points further to the **right** indicate a stronger positive contribution to the model output.
* Points further to the **left** indicate a stronger negative contribution.
* **Red** represents higher feature values.
* **Blue** represents lower feature values.
* A larger horizontal spread indicates a greater range of impact on individual predictions.


### Key SHAP Findings

The most important patterns observed from the SHAP analysis were:

* **`num_tech_tickets`** was the most influential feature and had the largest SHAP value range.
* **`contract_Month-to-month`** was strongly associated with higher churn predictions, while `contract_Two year` generally pushed predictions in the opposite direction.
* **Shorter tenure**, particularly the `0–20M` tenure group, was associated with higher churn predictions.
* Customers with **`online_security_No`** generally received stronger churn-oriented contributions.
* **Fiber optic** internet service showed stronger positive contributions toward churn compared with DSL.
* Higher **monthly charges** tended to increase churn predictions, while higher `total_charges` often moved predictions in the opposite direction.
* **Electronic check** payment was associated with higher churn predictions.
* Lack of **technical support, device protection, and online backup** generally contributed toward higher churn predictions, although their effects varied in magnitude.

Overall, SHAP indicates that the model relies heavily on **customer support experience, contract type, tenure, internet service, and billing-related features**.

---

# 2. Model-Based Feature Importance

Random Forest provides a built-in feature importance measure based on the structure of the decision trees.

![Model-Based Feature Importance](figures/explainability/global_feature_importance_model_based.png)

### Key Findings

The model-based importance ranking showed that:

* **`num_tech_tickets`** was the most important feature.
* **`contract_Month-to-month`** and **`tenure`** ranked second and third.
* **`total_charges`** and **`monthly_charges`** had moderate importance.
* `online_security_No` and the `0–20M` tenure group also contributed substantially.
* `tech_support_No` had noticeable importance.
* Fiber optic internet service and two-year contracts provided useful predictive information but ranked lower than the strongest features.

Overall, the Random Forest relied primarily on **customer support history, contract type, tenure, and billing-related features**.

> Model-based feature importance reflects how features are used within the Random Forest and does not directly describe the direction of their effect on churn.

---

# 3. Permutation Feature Importance

Permutation feature importance measures how much model performance changes when the values of a feature are randomly shuffled.

![Permutation Feature Importance](figures/explainability/permutation_feature_importance.png)

### Key Findings

The permutation analysis showed that:

* **`num_tech_tickets`** was the most important feature.
* **`tenure`**, `contract_Month-to-month`, `total_charges`, and `monthly_charges` were also highly important.
* Service-related features such as internet service, online security, and technical support showed moderate importance.
* Demographic variables such as gender, partner status, and dependents contributed relatively little to predictive performance.

Overall, the model's predictive performance depended more heavily on **customer behavior, service usage, contract details, and billing information** than on basic demographic characteristics.

---

# 4. Comparing Feature Importance Methods

The three feature-importance techniques were compared by ranking the features from most to least important.

### Ranking Comparison
![Feature Importance Ranking Comparison](figures/explainability/feature_importance_ranking_comparison.png)


### What the Comparison Shows

The comparison reveals strong agreement among the three explainability approaches.

Most notably:

* **`num_tech_tickets` ranked #1 across all three methods.**
* **`contract_Month-to-month` ranked #2 across all three methods.**
* **`tenure` ranked #3 across all three methods.**
* `total_charges` consistently ranked within the top five.
* `online_security_No` and `tech_support_No` also remained among the higher-ranked features.
* Some features showed larger differences between methods, such as `online_backup_No` and `tenure_group_0-20M`.

This consistency provides stronger evidence that the model's predictions are substantially driven by **technical support interactions, contract type, and customer tenure**, rather than these patterns appearing only under a single importance technique.

### Why Do the Rankings Differ?

The three approaches measure different aspects of model behavior:

| Method                     | What It Measures                                               |
| -------------------------- | -------------------------------------------------------------- |
| **SHAP**                   | How features contribute to individual model outputs            |
| **Model Importance**       | How features are used within Random Forest trees               |
| **Permutation Importance** | How much model performance changes when a feature is disrupted |

Therefore, differences in ranking are expected.

A feature can have high SHAP importance but lower permutation importance, for example, if its information overlaps with other correlated features.

---

# 5. Global Explainability Summary

Across the three approaches, several themes consistently emerged.

### 👥 Customer Support Experience

`num_tech_tickets` was the strongest feature across **all three methods**, ranking first in each.

This suggests that technical support interactions contain substantial predictive information for the model.

### 📄 Contract Type

`contract_Month-to-month` consistently ranked second.

Month-to-month contracts therefore represent one of the strongest predictive signals used by the model.

### ⏳ Customer Tenure

`tenure` ranked third across all three approaches.

The model therefore places substantial importance on how long a customer has remained with the company.

### 💳 Billing & Charges

`total_charges`, `monthly_charges`, and `payment_method_Electronic check` also showed meaningful importance, although their rankings varied between methods.

### 🛠️ Service Features

Internet service, online security, technical support, device protection, and online backup contributed to predictions to varying degrees.

### 👤 Demographics

Demographic variables generally showed lower importance compared with customer behavior, contract, tenure, service, and billing features.

---

# 6. Local Explanation — Individual Customer

Global feature importance explains the model's behavior across the entire dataset.

However, it does not answer:

> **Why did the model predict churn for this particular customer?**

To answer this, a local SHAP explanation was generated for an individual customer.

### Customer Prediction

| Property                 | Value         |
| ------------------------ | ------------- |
| Customer Index           | **5**         |
| Predicted Class          | **Not Churn** |
| Churn Probability        | **3.8%**      |
| Classification Threshold | **0.35**      |

### Local SHAP Explanation

![Local SHAP Explanation](figures/explainability/shap_waterfall_customer_5.png)

### Interpretation

The local explanation identifies the features that pushed this individual customer's prediction toward or away from the predicted class.

#### Factors Increasing Churn Prediction
The strongest factors pushing the prediction away from churn were:
- Not having a month-to-month contract — the largest individual negative contribution.
- num_tech_tickets — contributed negatively to the churn prediction for this customer.
- Higher tenure — contributed toward a lower churn prediction.
- Not being in the 0–20M tenure group — reduced the churn prediction.
- Not being a Fiber optic customer — contributed toward a lower prediction.
- One-year contract — further reduced the predicted churn risk.
- Not being without online security or technical support — also contributed negatively.

This demonstrates how the model can provide more than a churn probability by showing the **specific factors contributing to an individual prediction**.

---

# 7. Overall Conclusion

The explainability analysis provides complementary views of the final Random Forest model.

Across SHAP, model-based importance, and permutation importance, the most consistent predictive signals were:

1. **Technical support tickets**
2. **Month-to-month contract**
3. **Customer tenure**
4. **Billing and charge-related features**
5. **Internet and subscribed service features**

The fact that `num_tech_tickets`, `contract_Month-to-month`, and `tenure` ranked **1st, 2nd, and 3rd respectively across all three methods** provides particularly strong consistency in the model's global behavior.

The local SHAP analysis complements these global findings by showing how the same model reasoning can be applied to an individual customer.

Together, these techniques make the churn prediction pipeline more interpretable and provide a clearer connection between **model predictions, customer characteristics, and potential business actions**.

---

## ⚠️ Important Interpretation Note

Feature importance and SHAP values describe **model behavior**, not causal relationships.

For example, if `num_tech_tickets` has high importance, this means the feature provides substantial predictive information to the model. It does not necessarily mean that increasing or decreasing technical support tickets would directly cause a customer to churn.

The results should therefore be interpreted alongside the exploratory analysis, business context, and model evaluation.

---

## 📚 Related Documentation

* [EDA Findings](eda_findings.md)
* [Model Evaluation](model_evaluation.md)
* [Project README](../README.md)
