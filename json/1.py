import json

#opening thw file in the write mode
with open("data.json","w") as f:
    #data to be written
    org_emp = {
        "name": "John Doe",
        "age": 30,
        "city": "New York",
        "is_student": False,
        "courses": ["Math", "Science", "History"],
        "address": {
            "street": "123 Main St",
            "zip": "10001"
        }
    }
    #converting python object to json string and writing to file
    json_emp = json.dump(org_emp)
    
    f.write(json_emp)
    
print("Data written to data.json successfully.")