| `Feature Name` | `Description`| `Values`|
|--------------|------------|------------|
| **customerID**   | unique id for each customer | |
| **gender**       | gender of the customer | *('male', 'female')*|
| **SeniorCitizen**| whether the customer is a senior citizen or not | *('0', '1')*|
| **Partner**   | whether the customer has a partner | *('Yes', 'No')* | 
| **Dependents**   | whether the customer has any dependents | *('Yes', 'No')* | 
| **tenure**   | amount of time of the customer with the company | *in months* |
| **PhoneService**   | whether the customer has has a phone service  | *('Yes', 'No')* |
| **MultipleLines**   | whether has multiple lines | *('Yes', 'No', 'No phone service')* |
| **InternetService**   | type of internet service the customer has opted for | *('DSL', 'Fiber optic', 'No')* |
| **OnlineSecurity**   | whether customer has opted for the service --> OnlineSecurity | *('Yes', 'No', 'No internet service')* |
| **OnlineBackup**   | whether customer has opted for the service --> OnlineBackup | *('Yes', 'No', 'No internet service')* |
| **DeviceProtection**   | whether customer has opted for the service --> DeviceProtection | *('Yes', 'No', 'No internet service')* |
| **TechSupport**   | whether customer has opted for the service --> TechSupport | *('Yes', 'No', 'No internet service')* |
| **StreamingTV**   | whether customer has opted for the service --> StreamingTV |  *('Yes', 'No', 'No internet service')* |
| **Contract**   | Type of contract customer has opted for | *('YMonth-to-monthes', 'One year', 'Two year')* |
| **PaperlessBilling**   | whether the customer prefers paperless billing or not | *('Yes', 'No')* |
| **PaymentMethod**   | payment method chosen by the customer | *(`Electronic check, Mailed check, Bank transfer (automatic), Credit card (automatic)')* |
| **MonthlyCharges**   | monthly charges customer is billed for |
| **TotalCharges**   | total charges of the customer |
| **Churn**   | Customers who left within the last month  (the target column) | *('Yes', 'No')* |