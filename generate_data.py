"""Generate a reproducible synthetic hospital dataset for the dashboard."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000

# Department totals and gender totals mirror the supplied dashboard's charts.
departments = (['Pediatrics'] * 220 + ['Orthopedics'] * 200 + ['General'] * 190 +
               ['Cardiology'] * 210 + ['Neurology'] * 180)
rng.shuffle(departments)
genders = ['Male'] * 520 + ['Female'] * 480
rng.shuffle(genders)
disease_labels = ['Diabetes', 'Fever', 'Asthma', 'Heart Attack', 'Migraine', 'Fracture']
disease_counts = [177, 141, 162, 170, 175, 175]
diseases = sum(([label] * count for label, count in zip(disease_labels, disease_counts)), [])
rng.shuffle(diseases)

# Integer ages with an exact mean of 44.3.
ages = rng.integers(18, 85, size=n)
delta = 44300 - int(ages.sum())
for i in range(n):
    if delta == 0:
        break
    if delta > 0:
        change = min(delta, 100 - int(ages[i]))
    else:
        change = max(delta, 0 - int(ages[i]))
    ages[i] += change
    delta -= change

# Exact reference totals: treatment cost ₹104,402,316 and mean recovery 79.2%.
costs = rng.integers(12000, 160000, size=n, dtype=np.int64)
costs[0] += 104_402_316 - int(costs.sum())
recovery = rng.uniform(60, 98, size=n)
recovery += 79.2 - float(recovery.mean())
recovery = np.clip(recovery, 0, 100)
# Re-center after clipping (the generated range is sufficiently far from limits).
recovery += 79.2 - float(recovery.mean())

start = pd.Timestamp('2023-01-01')
admission_dates = start + pd.to_timedelta(rng.integers(0, 365, size=n), unit='D') + pd.to_timedelta(rng.integers(0, 24, size=n), unit='h')
doctors = np.array(['Dr.Verma', 'Dr.Mehta', 'Dr.Singh', 'Dr.Sharma', 'Dr.Khan'])
records = pd.DataFrame({
    'Patient_ID': np.arange(1001, 1001 + n),
    'Age': ages,
    'Gender': genders,
    'Department': departments,
    'Disease': diseases,
    'Admission_Date': admission_dates,
    'Stay_Days': rng.integers(2, 26, size=n),
    'Treatment_Cost': costs,
    'Recovery_Rate': np.round(recovery, 1),
    'Doctor': rng.choice(doctors, size=n)
})
# Preserve exact mean after rounding to one decimal place.
records.loc[0, 'Recovery_Rate'] = round(records.loc[0, 'Recovery_Rate'] + (79.2 - records['Recovery_Rate'].mean()) * n, 1)

out = Path(__file__).parent / 'data' / 'hospital_patient_records.csv'
out.parent.mkdir(parents=True, exist_ok=True)
records.to_csv(out, index=False)
print(f'Created {len(records)} synthetic records at {out}')
print('Patients:', len(records), '| Average age:', records.Age.mean(), '| Cost:', records.Treatment_Cost.sum(), '| Recovery:', records.Recovery_Rate.mean())
