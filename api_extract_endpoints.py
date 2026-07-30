import json

with open("openapi.json") as f:
    spec = json.load(f)

for path, methods in spec["paths"].items():
    for method in methods:
        print(method.upper(), path)
