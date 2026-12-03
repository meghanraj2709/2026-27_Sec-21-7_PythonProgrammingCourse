#program that counts lines, words and characters in a text file
file_name = input("Enter the file name: ")
text = "Learning File Handling in python programming"
with open("D:\\python\\unit 4 tasks\\"+ file_name, "r") as file:
    content = file.read()
line_count = len(content.splitlines()) if text else 0
word_count = len(content.split())
char_count = len(content)

print("Lines:", line_count)
print("Words:", word_count)
print("Characters:", char_count)