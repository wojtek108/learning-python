import json

with open("google_oauth.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(data)

json_str = json.dumps(data, indent = 4)
with open("formatted_google_oauth.json", "w", encoding="utf-8") as file:
    file.write(json_str)
