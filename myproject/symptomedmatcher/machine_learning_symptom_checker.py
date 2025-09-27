from preprocess import load_data, encode_data, split_data, save_model, load_model
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier

symptoms_data = load_data('symptoms.csv')
symptoms = symptoms_data['symptom']
diseases = symptoms_data['disease']

# Encode data
symptoms_encoded, diseases_encoded, mlb = encode_data(symptoms, diseases)

# Split data
X_train, X_test, y_train, y_test = split_data(symptoms_encoded, diseases_encoded)

# Initialize multi-output classifier with Random Forest as base estimator
multi_target_rf = MultiOutputClassifier(RandomForestClassifier(n_estimators=100, random_state=42))

# Train the model
multi_target_rf.fit(X_train, y_train)

# Save the trained model
save_model(multi_target_rf, 'symptom_checker_model.pkl')
