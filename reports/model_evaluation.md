# Model Evaluation & Selection

This document summarizes the model comparison, hyperparameter tuning, confusion matrix analysis, and classification threshold experimentation performed for the customer churn prediction task.

The primary objective was to identify customers likely to churn, so **Churn Recall and Churn F1-score** were given particular importance during model selection.

---

## 1. Models Compared

Four classification models were evaluated:

* Logistic Regression
* Decision Tree
* K-Nearest Neighbors (KNN)
* Random Forest

The models were initially evaluated using:

* Precision
* Recall
* F1-score
* Confusion matrix

![Initial Model Performance](figures/model_performance/model_metrics_comparison.png)

---

## 2. Hyperparameter Tuning

Hyperparameter tuning was applied to all four models to improve their performance and provide a fairer comparison.

![Tuned Model Performance](figures/model_performance/tuned_model_metrics_comparison.png)

After tuning, Random Forest provided the strongest overall balance of performance.

### Tuned Random Forest — Default Threshold

At the default classification threshold of **0.50**, the tuned Random Forest achieved the following metric on Churn Class:

| Metric   |       Score |
| -------- | ----------: |
| Recall   |   **83.9%** |
| F1-score |   **73.0%** |

It also maintained strong performance for the **Not Churn** class, including **93.5% precision**.

---

## 3. Confusion Matrix Comparison

![Tuned Models Confusion Matrix](figures/model_performance/tuned_models_confusion_matrix_comparison.png)

The confusion matrices provided additional insight into how the models handled actual churners and non-churners.

At the default threshold of 0.50, Random Forest:

* Correctly identified **390 churners**
* Produced **75 false negatives**
* Had the lowest number of false negatives among the evaluated models
* Maintained strong performance on the Not Churn class

Although Random Forest produced more false positives than some other models, this trade-off is reasonable for a churn prediction problem.

Missing an actual churner may represent a greater business cost than incorrectly flagging a customer for potential retention action.

---

## 4. Final Model Selection

### 🌲 Tuned Random Forest

The **tuned Random Forest** was selected as the final model.

The decision was based primarily on its performance on the most important churn-related metrics:

* Strong Churn Recall
* Strong Churn F1-score
* Low number of false negatives
* Strong performance on the Not Churn class
* Good overall balance between precision and recall

Logistic Regression achieved slightly higher Churn Recall during the initial comparison, but Random Forest provided the stronger overall balance after tuning.

---

## 5. Classification Threshold Experimentation

After selecting Random Forest, different probability thresholds were tested to further improve churn detection.

The default threshold of **0.50** was compared with lower thresholds.

### Threshold Comparison
![Confusion MAtrix to find optimal threshold values](figures/model_performance/churn_prediction_threshold_analysis.png)

### Why Lower the Threshold?

The default threshold of 0.50 requires the model to assign at least a 50% churn probability before classifying a customer as likely to churn.

Lowering the threshold to **0.35** makes the model more sensitive to potential churners.

This resulted in:

* **390 → 427** correctly identified churners
* **75 → 38** false negatives
* Approximately **49% reduction in false negatives**
* Increased false positives: **213 → 316**

For this project, the increase in false positives was considered an acceptable trade-off because the primary objective is to identify customers who may churn.

---

## 6. Choosing the Final Threshold
A threshold of **0.30** identified even more potential churners, but increased false positives to **333** without providing a better F1-score than the 0.35 threshold.

Therefore, **0.35** was selected as the final classification threshold.

### Final Configuration

| Component                | Selection                |
| ------------------------ | ------------------------ |
| Model                    | **Tuned Random Forest**  |
| Classification Threshold | **0.35**                 |
| Primary Objective        | Maximize churn detection |
| Key Consideration        | Reduce false negatives   |

The final threshold provides a practical balance between **identifying potential churners** and **limiting unnecessary retention actions**.

---

## 7. Final Model Performance

After threshold optimization, the final model achieved:

| Metric    | Overall Score |
| --------- | ---------: |
| Accuracy  |  **80.0%** |
| Precision |  **57.0%** |
| Recall    |  **92.0%** |
| F1-score  |  **71.0%** |
| ROC-AUC   |  **91.2%** |

The increase in True Negatives compared with the default 0.50 threshold demonstrates the impact of treating the classification threshold as a business decision rather than simply using the default value.
---

## 📌 Conclusion

The evaluation process resulted in a **tuned Random Forest with a 0.35 classification threshold** as the final churn prediction model.

The selection was driven by the project's primary objective: **identify as many potential churners as possible while maintaining a reasonable level of false positives**. This resulted in a strong churn recall of 92%, meaning the model successfully identifies the majority of customers who are likely to churn, while achieving a churn precision of 57%.

This model is subsequently used by the prediction pipeline and explained using SHAP and other feature-importance techniques.

---

### Related Documentation

* [EDA Findings](eda_findings.md)
* [Model Explainability](model_explainability.md)
* [Project README](../README.md)
