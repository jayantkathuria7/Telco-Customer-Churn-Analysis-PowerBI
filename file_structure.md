## Project File Structure

```text
Telco-Customer-Churn-Analysis-PowerBI/
├── artifacts/                                      # Generated ML artifacts that are not model versions
│   └── preprocessing_pipeline.pkl                  # Fitted preprocessing pipeline used during inference
│
├── config/                                         # Centralized project configuration
│   ├── __init__.py                                 # Makes config a Python package
│   ├── defaults.py                                 # Default configuration values
│   ├── param_grid.py                               # Hyperparameter grids for model tuning
│   ├── paths.py                                    # Centralized paths used throughout the project
│   └── validation_rules.py                         # Data and input validation rules
│
├── data/                                           # Raw and processed datasets
│   ├── processed/                                  # Cleaned and model-ready data
│   │   ├── X_test.pkl                              # Test feature set
│   │   ├── X_train.pkl                             # Training feature set
│   │   ├── y_test.pkl                              # Test target values
│   │   ├── y_train.pkl                             # Training target values
│   │   └── cleaned_data.csv                        # Cleaned customer dataset
│   │
│   └── raw/                                        # Original source data
│       ├── data_dictionary.md                      # Description of raw dataset fields
│       └── telco_customers_raw.xlsx                # Original Telco customer dataset
│
├── models/                                         # Trained models and model registry
│   ├── archive/                                    # Previously used model versions
│   │   └── random_forest_v1.0.pkl                  # Archived Random Forest model, version 1.0
│   │
│   ├── current/                                    # Model currently used for prediction
│   │   └── random_forest_v1.1.pkl                  # Current Random Forest model, version 1.1
│   │
│   └── models_metadata.json                        # Metadata and evaluation metrics for trained models
│
├── notebooks/                                      # Exploratory analysis and experimentation
│   ├── 01_data_cleaning.ipynb                      # Data cleaning and preparation
│   ├── 02_eda.ipynb                                # Exploratory data analysis
│   ├── 03_feature_eng.ipynb                        # Feature engineering
│   ├── 04_churn_model.ipynb                        # Model training, tuning and evaluation
│   └── 05_model_explainability.ipynb               # Model interpretation and explainability analysis
│
├── reports/                                        # Analysis findings and generated visualizations
│   ├── figures/                                    # Generated plots and charts
│   │   ├── eda/                                    # Exploratory data analysis visualizations
│   │   │   ├── account_features_distribution.png
│   │   │   ├── class_distribution.jpg
│   │   │   ├── demographic_features_distribution.png
│   │   │   ├── internet_users_features_distribution.png
│   │   │   ├── numerical_features_distribution.png
│   │   │   ├── phone users_features_distribution.png
│   │   │   └── phone_users_features_distribution.png
│   │   │
│   │   ├── explainability/                         # Model explainability visualizations
│   │   │   ├── global_feature_importance_model_based.jpg
│   │   │   ├── permutation_feature_importance.jpg
│   │   │   ├── shap_summary_plot.jpg
│   │   │   └── shap_waterfall_customer_5.jpg
│   │   │
│   │   └── model_performance/                      # Model evaluation visualizations
│   │       ├── churn_prediction_threshold_analysis.png
│   │       ├── model_metrics_comparison.png
│   │       ├── tuned_model_metrics_comparison.png
│   │       └── tuned_models_confusion_matrix_comparison.png
│   │
│   └── eda_findings.md                             # Key findings from exploratory data analysis
│
├── src/                                            # Reusable Python source code
│   ├── data/                                       # Data processing and analysis functionality
│   │   ├── __init__.py                             # Makes data a Python package
│   │   ├── explain.py                              # Model explainability functionality
│   │   ├── features.py                             # Feature engineering functionality
│   │   ├── preprocessing.py                        # Data cleaning and preprocessing functionality
│   │   └── visualization.py                        # Data visualization functionality
│   │
│   ├── models/                                     # Model-related functionality
│   │   ├── __init__.py                             # Makes models a Python package
│   │   ├── metrics.py                              # Model evaluation metric calculations
│   │   └── utils.py                                # Model saving, loading, versioning and management
│   │
│   └── pipelines/                                  # End-to-end ML workflows
│       ├── __init__.py                             # Makes pipelines a Python package
│       ├── predict.py                              # Loads the current model and generates predictions
│       └── train.py                                # Trains, evaluates and saves models
│
├── .gitignore                                      # Files and directories excluded from Git
├── README.md                                       # Main project documentation
├── app.py                                          # Application entry point for model interaction
├── dashboard_1.png                                 # Screenshot of Power BI dashboard page 1
├── dashboard_2.png                                 # Screenshot of Power BI dashboard page 2
├── file_structure.md                               # Documentation of the project structure
├── requirements.txt                                # Python dependencies required by the project
├── sample_input.csv                                # Example input data for predictions
└── telco_churn.pbix                                # Power BI report containing the churn dashboard
```