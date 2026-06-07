import joblib

model = joblib.load("../models/disease_model.pkl")
encoder = joblib.load("../models/label_encoder.pkl")

# Example symptoms
symptoms = [0] * 132

# itching
symptoms[0] = 1

# skin rash
symptoms[1] = 1

prediction = model.predict([symptoms])

disease = encoder.inverse_transform(prediction)

print("Predicted Disease:", disease[0])