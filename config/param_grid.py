RANDOM_FOREST_GRID = {
    "classifier__n_estimators": [100,200,300],
    "classifier__max_depth": [None,10,20,30],
    "classifier__min_samples_split": [2,5,10],
    "classifier__min_samples_leaf": [1,2,4],
    "classifier__max_features": ["sqrt","log2"],
    "classifier__class_weight": [None,"balanced"]
}