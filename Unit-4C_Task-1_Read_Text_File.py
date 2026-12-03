#program that reads sample.txt and displays its content
file_name = input("Enter the file name:")
with open("D:\\python\\unit 4 tasks\\"+ file_name, "r") as file:
    content = file.read()
print(content)
