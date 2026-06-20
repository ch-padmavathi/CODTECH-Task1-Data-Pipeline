# ==========================================
# TASK 1: DATA PIPELINE DEVELOPMENT
# CODTECH INTERNSHIP
# ==========================================

# Import required libraries
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

# ==========================================
# EXTRACT PHASE
# ==========================================

print("Loading Dataset...")

# Read CSV file
data = pd.read_csv("student_data.csv")

print("\nOriginal Dataset:")
print(data)

# ==========================================
# TRANSFORM PHASE
# ==========================================

print("\nHandling Missing Values...")

data["Age"] = data["Age"].fillna(data["Age"].mean())
data["Marks"] = data["Marks"].fillna(data["Marks"].mean())

print("\nDataset After Handling Missing Values:")
print(data)

# ==========================================
# ENCODING CATEGORICAL DATA
# ==========================================

print("\nEncoding Gender Column...")

encoder = LabelEncoder()

data["Gender"] = encoder.fit_transform(data["Gender"])

print("\nDataset After Encoding:")
print(data)

# ==========================================
# FEATURE SCALING
# ==========================================

print("\nScaling Age and Marks Columns...")

scaler = StandardScaler()

data[["Age", "Marks"]] = scaler.fit_transform(
    data[["Age", "Marks"]]
)

print("\nDataset After Scaling:")
print(data)

# ==========================================
# LOAD PHASE
# ==========================================

output_file = "processed_student_data.csv"

data.to_csv(output_file, index=False)

print("\nProcessed Dataset Saved Successfully!")
print("File Name:", output_file)

# ==========================================
# END OF PROJECTpython --version

# ==========================================