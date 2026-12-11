
# try:
#     file = open("words.txt","r")
#     a_dict = {"key" : "value"}
#     print(a_dict["key"])
#
# except FileNotFoundError:
#     with open("words.txt", "w") as file:
#         file.write("plane")
#
# except KeyError as error_message:
#     print(f"key {error_message} not found")
#
# else:
#     content = file.read()
#     print(content)
#
# finally:
#     file.close()
#     print("File closed")

#RAISING MY OWN ERROR
# height = float(input("Height: "))
# weight = int(input("Weight: "))
#
# if height > 3:
#     raise ValueError("Human height should not be over 3 meters")
#
# bmi = weight / (height ** 2)
# print(f"BMI: {bmi}")
#


fruits = ["Apple", "Pear", "Orange"]

try:
    def make_pie(index):
        fruit = fruits[index]
        print(fruit + " pie")

    make_pie(4)

except IndexError:
    print("fruit" + " pie")