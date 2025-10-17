from sklearn.dummy import DummyRegressor
import pandas as pd
import joblib

# Example dataset (use same features your game collects)
data = pd.DataFrame({
    'accuracy':[60, 70, 80, 90, 85, 75],
    'reaction_time':[1.2, 0.8, 0.6, 0.5, 0.7, 0.9],
    'completion_time':[50, 40, 30, 25, 35, 45]
})

# Use accuracy as target for simplicity
target = data['accuracy']

# Dummy model predicts mean by default
model = DummyRegressor(strategy='mean')
model.fit(data[['accuracy','reaction_time','completion_time']], target)

# Save model
joblib.dump(model, 'cognitive_model.pkl')
print("ML model created as cognitive_model.pkl")
