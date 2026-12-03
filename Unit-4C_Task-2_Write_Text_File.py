#program that writes a line of text to output.txt
file_name = input("Enter the file name: ")
text = "Learning File Handling in python programming"
with open("D:\\python\\unit 4 tasks\\"+ file_name, "w") as file:
    content = file.write(text)
print(f"The text is written to",file_name)