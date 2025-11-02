width_string = input("What is the width of the rectangle?")
width_number = int(width_string)
height_string = input("What is the height of the rectangle?")
height_number = int(height_string)
#Caculator
area_result = width_number * height_number
perimeter = (width_number + height_number) * 2

print("---Your rectangle starts---")
print("Area:", area_result)
print("Perimeter", perimeter)