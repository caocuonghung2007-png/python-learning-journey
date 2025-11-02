# --- 1. The Blueprint (The 'class') ---
class Student:
    # This is the "constructor" - the special function
    # that runs when you CREATE a new student object.
    # 'self' refers to the object itself.
    def __init__(self, student_name, student_id):
        # We save the data INSIDE the object
        self.name = student_name
        self.id = student_id
        print("A new student object was created!")

    # --- 2. The "Method" (A function inside a class) ---
    def introduce(self):
        # 'self' lets the object access its own data
        print("Hello, my name is " + self.name)
        print("My ID number is: " + self.id)

# --- 3. The Main Program (Creating the 'objects') ---
# We use the blueprint to build two actual students.
# This calls the __init__ method.
s1 = Student("Alice", "12345")
s2 = Student("Bob", "67890")

# --- 4. Calling the Methods ---
# We ask each object to perform its action.
s1.introduce()  # This will print Alice's info
s2.introduce()  # This will print Bob's info