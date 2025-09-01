example_dict = {"name": "Alice",
                "age": 30,
                "city": "New York",
                "Diagnosis" : "diabetes"}

duplicate_key_dict = {"name": "Alice", "name": "Bob"}
print(duplicate_key_dict)

example_dict = {"name": "Alice", "age": 30, "city": "New York"}
length = len(example_dict)
print(length)

dict1 = {"name": "Alice", "age": 30}
dict2 = dict(name="Alice", age=30)
print(dict1)
print(type(dict2))

example_dict = {"name": "Alice", "age": 30,"diagnosis": "diabetes"}
print(example_dict.get("diagnosis"))
print(example_dict["name"])
print(example_dict.get("age2"))
print(f"the age of the patient is {example_dict.get('age')}")

example_dict = {"name": "Alice", "age": 30}
print(example_dict.keys())
print(example_dict.values())
print(example_dict.items())
for key,value in example_dict.items():
    print(f"key : {key} ---- {value}")


example_dict = {"name": "Alice", "age": 30}
print(example_dict)
example_dict["name"] = "Sam"
example_dict["age"] = 31
print(example_dict)

example_dict = {"name": "Alice", "age": 30}
example_dict["city"] = "New York"
print(example_dict)

example_dict = {"name": "Alice", "age": 30}
del example_dict["age"]
print(example_dict)

# OR using pop()
example_dict.pop("name")
print(example_dict)

example_dict = {"name": "Alice", "age": 30}
for key in example_dict:
    print(key)

for value in example_dict.values():
    print(value)

for key, value in example_dict.items():
    print(f"{key}: {value}")