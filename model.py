import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib

# Load dataset
data = pd.read_csv("student_performance.csv")

# Remove extra spaces
data.columns = data.columns.str.strip()

# Encode only text columns
gender_encoder = LabelEncoder()
support_encoder = LabelEncoder()

data["Gender"] = gender_encoder.fit_transform(data["Gender"])
data["ParentalSupport"] = support_encoder.fit_transform(data["ParentalSupport"])

# Features
X = data[
    [
        
        "StudyHoursPerWeek",
        "AttendanceRate",
        "PreviousGrade",
        "ExtracurricularActivities",
        "ParentalSupport",
    ]
]

# Target
y = data["FinalGrade"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("Accuracy:", model.score(X_test, y_test))

joblib.dump(model, "model.pkl")

print("Model Saved Successfully!")