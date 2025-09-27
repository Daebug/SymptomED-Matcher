import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.model_selection import train_test_split
import joblib

def load_data(file_path):
    return pd.read_csv(file_path)

def encode_data(symptoms, diseases):
    mlb = MultiLabelBinarizer()
    symptoms_encoded = mlb.fit_transform(symptoms.str.split(', '))
    diseases_encoded = mlb.fit_transform(diseases.str.split(', '))
    return symptoms_encoded, diseases_encoded, mlb

def split_data(X, y, test_size=0.2, random_state=42):
    return train_test_split(X, y, test_size=test_size, random_state=random_state)

def save_model(model, file_path):
    joblib.dump(model, file_path)

def load_model(file_path):
    return joblib.load(file_path)
