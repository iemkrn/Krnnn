import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load student dataset
data = pd.read_csv("student_data.csv")

# Input features
X = data[
    [
        "study_hours",
        "attendance",
        "previous_marks",
        "assignment_marks",
        "sleep_hours"
    ]
]

# Target output
y = data["final_marks"]

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# Create Machine Learning model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

# Calculate accuracy metrics
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

# Save trained model
with open("student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Machine Learning Model Trained Successfully!")
print("-------------------------------------------")
print("Total Dataset Records:", len(data))
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 2))
print("Model Saved Successfully!")
