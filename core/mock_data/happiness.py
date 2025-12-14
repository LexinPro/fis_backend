import json
from core.fuzzy_inference_system import FuzzyInferenceSystem
import pandas as pd


with open('test_data/happiness_config.json', 'r', encoding='utf-8') as file:
    config = json.load(file)

df = pd.read_csv('test_data/happiness_data.csv')
data = {column: df[column].values for column in df.columns}

fis = FuzzyInferenceSystem()
fis.import_system(config)

fis.fit(data)
print("Система после обучения")
print(fis)
print("\n")

input = {
    "age": 26,
    "gender": 0,
    "daily_screen_time": 3
}
print("Входные данные:", input)

print("Результат:", fis.get_result(input))
