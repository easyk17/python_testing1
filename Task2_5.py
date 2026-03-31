source = open("C:\\Users\\easyk\\OneDrive\\Desktop\\webDev-2.txt", "r")
content = source.read()
print(content)

import os

filepath = "C:\\Users\\easyk\\OneDrive\\Desktop\\webDev-2.txt"

# First folder name seperate 
folder, filename = os.path.split(filepath)

# Then Filename and extension seperate 
name, extension = os.path.splitext(filename)

print("Folder:", folder)
print("File Name: ", name)
print("Extension: ", extension)

new_folder = "C:\\Users\\easyk\\Documents\\"
new_filepath = new_folder + name + extension

destination = open(new_filepath, "w")
destination.write(content)
destination.close()

print(" New File created :", new_filepath)