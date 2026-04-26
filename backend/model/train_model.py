"""
This file is to preprocess and train the machine learning model
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder # This is for one hot enconding using scikit learns instead of pd.get_dummied
from sklearn.compose import ColumnTransformer # This is used to perfrom operatiion on all columns at once
from sklearn.pipeline import Pipeline # preprocessing - Train
import joblib # For saving the model

def train_model(df):

    """Train a machine learning model on the provided DataFrame."""

    # Separate tips and rest of the variables as X and y
    X = df.drop("tip", axis=1) # Feature(Input Data)
    y = df["tip"] # Target tip(Tip Amount)

    # Identify categorical and numerical columns
    categorical_cols = X.select_dtypes(include=["category"]).columns, # Text Type.
    numerical_cols = X.select_dtypes(exclude=["category"]).columns # Number Type.

    # One hot encoding for categorical variables
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", "passthrough", numerical_cols), #direct pass (no change)
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols), #One Hot Encoding
        ]
    )
    # create a pipeline that first transforms the data then fits the model  
    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("regressor", RandomForestRegressor(n_estimators=100)),
        ]
    )

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) #80% → training, 20% → testing

    # Fill the model
    model.fit(X_train, y_train) # Model learns (training process)

    return model #Trained model return