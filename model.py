import joblib

# Load trained model
model = joblib.load("model.pkl")

def predict_accident(weather, traffic, speed, road, time):
    data = [[weather, traffic, speed, road, time]]
    prediction = model.predict(data)

    return prediction[0]