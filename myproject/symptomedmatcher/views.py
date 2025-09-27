from django.shortcuts import render
from .preprocess import load_model
import pandas as pd
import os
from django.conf import settings

# Get the current directory path
current_dir = os.path.dirname(os.path.abspath(__file__))

# Load the trained model
multi_target_rf = load_model(os.path.join(current_dir, 'symptom_checker_model.pkl'))

# Load the CSV data into a DataFrame
symptoms_data = pd.read_csv(os.path.join(current_dir, 'symptoms.csv')) 

def about(request):
    return render(request, 'symptomedmatcher/about.html')


def symptom_checker(request):
    error_message = None
    predicted_diseases = None
    
    if request.method == 'POST':
        symptoms = request.POST.get('symptoms')
        print("Input Symptoms:", symptoms)
        
        if symptoms:
            symptoms = symptoms.lower().split(', ')
            print("Processed Symptoms:", symptoms)  
            
            # Find matching diseases for each symptom
            matching_diseases = []
            for symptom in symptoms:
                symptom = symptom.strip()
                diseases = symptoms_data[symptoms_data['symptom'].str.lower() == symptom]
                for _, row in diseases.iterrows():
                    matching_diseases.append({
                        'symptom': symptom,
                        'disease': row['disease'],
                        'treatment': row['treatment'],
                        'medicine': row['medicine'],
                        'home_remedies': row['home_remedies']
                    })
            
            if matching_diseases:
                predicted_diseases = matching_diseases
            else:
                error_message = "No matching diseases found for the provided symptoms."
        else:
            error_message = "Please enter symptoms."
    
    return render(request, 'symptomedmatcher/form.html', {'error_message': error_message, 'results': predicted_diseases}) 