import json

# json str to pthon obj - json.loads()
json_str = '{"name":"Lalit", "isTeacher":true}'

py_obj = json.loads(json_str)

print(type(py_obj), py_obj)

# python obj to json strn - json.dumps()
py_obj2 = {"name":"Lalit", "isTeacher":True}

json_str2 = json.dumps(py_obj2)
print(type(json_str2), json_str2)

# jab hame json file se read karna ho - json.load()
# jab hame json file me write karna ho - json.dump()

with open("data.json", "r") as f:
  py_obj = json.load(f)
print(type(py_obj), py_obj)


data = {"name":"Lalit", "age": 22, "isTeacher":True}
with open("data.json", "w") as f:
 json.dump(data, f)
