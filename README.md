# Student Performance Prediction System

An AI/ML-based web application that predicts estimated student final marks using
Linear Regression and presents analytics through a Streamlit interface.

## Features
- Student performance dashboard and charts
- Student prediction form
- Prediction history with CSV download
- Dataset preview and project information page

## Technology
Python, Streamlit, Pandas, NumPy, Scikit-learn, Linear Regression, Pickle

## Dataset
The included `student_data.csv` contains 300 simulated records.
Input features: `study_hours`, `attendance`, `previous_marks`,
`assignment_marks`, and `sleep_hours`.
Target: `final_marks`.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

To regenerate the dataset and train the model:
```bash
python create_dataset.py
python train_model.py
```

The trained model is stored in `student_model.pkl`. Keep the application,
dataset, and model in the same project directory when running locally.

## Note
Predicted marks are estimates from a model trained on simulated data, not
official academic results. Model performance may differ on real-world data.
