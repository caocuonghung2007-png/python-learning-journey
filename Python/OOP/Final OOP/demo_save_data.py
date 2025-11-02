import json # You must import the library first

# --- First, let's SAVE data ---
# This is the data we want to save
user_data = {
    "name": "Alice",
    "score": 150
}

# 'w' means 'write mode' (it will create or overwrite the file)
with open("data.json", "w") as f:
    json.dump(user_data, f, indent=4) # indent=4 makes it look pretty

print("Data saved!")

# --- Now, let's LOAD data ---
# (Imagine you closed and re-opened the program)

# 'r' means 'read mode'
with open("data.json", "r") as f:
    loaded_data = json.load(f)

print("Data loaded!")
print(loaded_data["name"]) # Will print "Alice"
print(loaded_data["score"]) # Will print 150