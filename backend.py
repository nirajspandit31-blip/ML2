from flask import Flask, request, jsonify
import pandas as pd
import joblib
from datetime import datetime

app = Flask(__name__)

csv_file = 'cognitive_dataset.csv'

# Load CSV or create new
try:
    cog_data = pd.read_csv(csv_file)
except FileNotFoundError:
    cog_data = pd.DataFrame(columns=['game','accuracy','reaction_time','attempts','completion_time','timestamp'])

# Load ML model
model = joblib.load('cognitive_model.pkl')

@app.route('/predict_cog', methods=['POST'])
def predict_cog():
    user_data = request.json
    user_data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    global cog_data
    cog_data = pd.concat([cog_data, pd.DataFrame([user_data])], ignore_index=True)
    cog_data.to_csv(csv_file, index=False)

    # Predict cognitive score
    df_user = pd.DataFrame([user_data])
    try:
        score = int(model.predict(df_user[['accuracy','reaction_time','completion_time']])[0])
    except:
        score = int(user_data.get('accuracy', 0))

    # Generate suggestions
    suggestions = []
    if user_data.get('accuracy',0) < 70:
        suggestions.append("Improve accuracy.")
    if user_data.get('reaction_time',0) > 1.0:
        suggestions.append("Reduce reaction time.")
    if user_data.get('completion_time',0) > 40:
        suggestions.append("Try to complete faster.")

    history = {
        'rounds': list(range(1, len(cog_data)+1)),
        'scores': cog_data['accuracy'].fillna(0).tolist(),
        'avg_per_game': [
            int(cog_data[cog_data['game']=='Game1']['accuracy'].mean() if 'Game1' in cog_data['game'].values else 0),
            int(cog_data[cog_data['game']=='Game2']['accuracy'].mean() if 'Game2' in cog_data['game'].values else 0),
            int(cog_data[cog_data['game']=='Game3']['accuracy'].mean() if 'Game3' in cog_data['game'].values else 0)
        ]
    }

    return jsonify({'score': score, 'suggestions': " ".join(suggestions), 'history': history})

if __name__ == '__main__':
    app.run(debug=True)
