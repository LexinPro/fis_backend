import json
from core.fuzzy_inference_system import FuzzyInferenceSystem
import pandas as pd


with open('test_data/products_config.json', 'r', encoding='utf-8') as file:
    config = json.load(file)

df = pd.read_csv('test_data/products_data.csv')
data = {column: df[column].values for column in df.columns}

fis = FuzzyInferenceSystem()
fis.import_system(config)

print("Система до обучения")
print(fis)
print("\n")

fis.fit(data)
print("Система после обучения")
print(fis)
print("\n")

print("Экспорт системы")
print(fis.export_system())
print("\n")

input = {
    "price": 6300,
    "rating": 4.8,
    "count": 216
}
print("Входные данные:", input)

print("Результат:", fis.get_result(input))