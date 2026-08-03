import pickle

files = [
    "models/autism_model.pkl",
    "models/best_model.pkl",
    "models/encoders.pkl"
]

for file in files:
    print("=" * 60)
    print("Checking:", file)

    try:
        with open(file, "rb") as f:
            obj = pickle.load(f)

        print("Type:", type(obj))

        if isinstance(obj, dict):
            print("Dictionary Keys:")
            print(list(obj.keys()))

    except Exception as e:
        print("ERROR:", e)