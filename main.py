
import json

data = {
    "name": "Rithika",
    "age": 20,
    "course": "Python"
}

print(json.dumps(data, indent=4))
schema = {
    "name": str,
    "age": int,
    "course": str
}

def validate(data):
    for key, value in schema.items():
        if key not in data or type(data[key]) != value:
            return False
    return True

print("Valid Output:", validate(data))
bad_data = {
    "name": "Rithika",
    "age": "twenty",
    "course": "Python"
}

print("Invalid Output:", validate(bad_data))
def repair(data):
    try:
        data["age"] = int(data["age"])
        if validate(data):
            return data
    except:
        return None
    return None

fixed = repair({
    "name": "Rithika",
    "age": "20",
    "course": "Python"
})

print("Repaired Output:", fixed)
def get_output(data, attempts=3):
    for i in range(attempts):
        if validate(data):
            return data
        data = repair(data)
        if data is None:
            break
    return {"error": "Invalid output"}

result = get_output({
    "name": "Rithika",
    "age": 20,
    "course": "Python"
})

print("Final Output:", result)
print("JSON Output:")
print(json.dumps(result, indent=4))
print("JSON Output:")
print(json.dumps(result, indent=4))
