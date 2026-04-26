"""
This file is to call functions from load_data and train_model to load, train and save the machine learning model
"""

import joblib
from data.load_data import load_data
from model.train_model import train_model

def train_and_save_model():

    """Load data, train the model, and save it to a file."""
    
    # Load the data
    df = load_data()  # this function provides the dataframe

    # Train the model
    model = train_model(df)  # this function provides the trained model

    # Save the trained model to a file
    joblib.dump(model, "random_forest_model.pkl")
    print("Model saved to random_forest_model.pkl")

if __name__ == "__main__":
    train_and_save_model()