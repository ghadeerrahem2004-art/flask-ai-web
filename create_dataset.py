import json
import csv
import os

# Read data.json
with open('data.json', 'r', encoding='utf-8') as f:
    diseases = json.load(f)

# Get all unique symptoms
all_symptoms = set()
for disease in diseases:
    for symptom in disease.get('symptoms', []):
        all_symptoms.add(symptom)

all_symptoms = sorted(list(all_symptoms))

# Create CSV
with open('symptoms_disease.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    # Header
    header = ['Disease'] + all_symptoms
    writer.writerow(header)
    
    # Data rows
    for disease in diseases:
        disease_name = disease['name']
        disease_symptoms = set(disease['symptoms'])
        row = [disease_name]
        for symptom in all_symptoms:
            row.append(1 if symptom in disease_symptoms else 0)
        writer.writerow(row)

print('CSV created successfully!')
print(f'Total diseases: {len(diseases)}')
print(f'Total symptoms: {len(all_symptoms)}')
