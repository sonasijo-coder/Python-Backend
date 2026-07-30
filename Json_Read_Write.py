import json

student = {
  "name" : "Sona",
  "age" : 23,
  "course" : "Python"
}

# write to json file

with open("student.json","w") as file:
  json.dump(student , file ,indent=4)

print("Data written successfully!")

# Read from json file
with open ("student.json", "r") as file:
  data = json.load(file)

print("Data read from file:")
print(data)

