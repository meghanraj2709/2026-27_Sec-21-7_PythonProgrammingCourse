# program that copies the content of sample.txt into copy.txt
source = "sample.txt"
destination = "copy.txt"
with open("D:\\python\\unit 4 tasks\\"+ source, "r") as src:
    content = src.read()
with open(destination, "w") as dest:
    dest.write(content)
print("Copied from", source, "to", destination)