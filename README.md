## 📊 Telco Customer Churn Analysis – Power BI Dashboard

This project presents an interactive Power BI dashboard analyzing customer churn patterns for a telecom company. It was completed as part of a virtual internship on the Forage platform and focuses on deriving actionable business insights using visual analytics.

---

### 📁 Dataset Overview

* **Source:** Forage (Virtual Internship Platform)
* **Records:** 7,043 customers
* **Target Variable:** `Churn` (Yes/No)
* **Data Type:** Tabular with customer service usage, demographics, tenure, and billing information

---

### 💡 Key Insights

1. **Contract Type & Churn:**

   * Customers on **month-to-month contracts** have the **highest churn rate (43%)**, compared to **two-year (3%)** and **one-year (11%)** contracts.

2. **Internet Service:**

   * **Fiber optic users** churn more frequently (**42% churn rate**) than DSL or customers without internet service.

3. **High-Risk Churn Profile:**

   * Customers with:

     * **Month-to-month contracts**
     * **Fiber optic internet**
     * **Low tenure**
     * **Electronic check payments**
     * **No tech support, no online security/backup, no device protection**
     * Are **female senior citizens with no partner or dependents**
     * → This segment has the **highest churn rate at 63–73%**.

4. **Tenure:**

   * Customers with **shorter tenure (<10 months)** show significantly higher churn compared to those with longer tenures.

5. **Payment Method:**

   * Customers paying via **electronic check** have a notably higher churn than other payment methods.

6. **Support Services:**

   * Absence of **tech support, online security, and backup** correlates with higher churn likelihood.

---

### 📈 Dashboard Features

* **Churn KPIs:** Overall churn rate, filtered churn rate by customer segments
* **Visual Breakdown:**

  * Churn by **contract type**, **tenure**, **monthly charges**, **services subscribed**
  * Breakdown by **gender**, **senior citizen**, **partner/dependent status**
  * Service usage pattern vs churn (e.g., Streaming, Tech Support)
  * Churn by **payment method**, **ticket logs**
* **Interactivity:** Slicers for key filters like Internet Service, Tech Support, Streaming Services, etc.

> 📌 Power BI visuals make it easy to drill down into churn patterns based on user attributes.

---

### 🛠️ Tools Used

* **Power BI** for data visualization
* Dataset provided by Forage (internship exercise)

---

### 📷 Screenshots

| Dashboard Page 1                                          |                            
| ------------------------------------------------------------------------------------------------------------------ |
![Dashboard1](https://github.com/jayantkathuria7/Telco-Customer-Churn-Analysis-PowerBI/blob/main/Dashboard%201.png)
| Dashboard Page 2                                          |  
|![Dashboard2](https://github.com/jayantkathuria7/Telco-Customer-Churn-Analysis-PowerBI/blob/main/Dashboard%202.png) |


---

### 🚀 How to Use

This project is best explored by opening the `.pbix` file in Power BI Desktop. No additional setup is required.

---

### 📌 Future Enhancements (Optional)

* Add **ML-based churn prediction model** (Python + Power BI)
* Integrate SQL layer for dynamic querying
* Add storytelling report (Power BI Bookmarks & Narration)

---

### 👨‍💻 Author

**Jayant Kathuria**
Aspiring Data Scientist | Power BI & ML Enthusiast
[LinkedIn](https://www.linkedin.com/in/jayantkathuria7/) • [GitHub](https://github.com/jayantkathuria7)
