import pandas as pd

df = pd.read_csv("data/vehicle_data.csv")

def get_details(number):
    result = df[df['number'] == number]

    if result.empty:
        return "Not Found"

    return result.to_dict(orient="records")[0]