#employee_file = open('employees.txt', "r")
#print(employee_file.readable())

# read whole file
#print(employee_file.read())

# read line by line
#print(employee_file.readline())

# covert file lines into list items
#print(employee_file.readlines())

employee_file = open('employees.txt', "a")
employee_file.write("\nNikita  27")


employee_file.close()