import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

def predict_load(cpu, memory, processes):
    return model.predict([[cpu, memory, processes]])[0]