source = open("C:\\Users\\easyk\\OneDrive\\Desktop\\webDev-2.txt", "r")
content = source.read()
source.close()
print(content)

destination = open("C:\\Users\\easyk\\Documents\\webDev-2.txt", "w")
destination.write(content)
destination.close()
print("File copy ho gayi")
