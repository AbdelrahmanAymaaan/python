'''
name = "Abdelrahman"
age = 25
pi = 3.14159
boolean_value = True
a = 10
b = 20

print(type(name)) #<class 'str'>
print(type(age)) #<class 'int'>
print(type(pi)) #<class 'float'>
print(type(boolean_value)) #<class 'bool'>
# f-string formatting istead of concatenation like print("Hello", name)
print(f"Hello, {name}!")
print(f"Age: {age}, Pi: {pi}, Boolean Value: {boolean_value}")


value = input("Enter a value: ")
print(f"You entered: {value}")

print(f"sum of {a} and {b} is: {a + b}")
print(a/b) # division
print(a//b) # floor division
'''

'''
##########################task1##########################
print("Task 1: a program that takes the name, age, University, and GPA of a student and prints them in a formatted string.")
name = input("Enter your name: ")
age = input("Enter your age: ")
university = input("Enter your university: ")
gpa = input("Enter your GPA: ")
print(f"Name: {name}, Age: {age}, University: {university}, GPA: {gpa}")
'''

'''
###########################Conditional Statements##########################
age = int(input("Enter your age: "))

if age >= 18:
    print("Adult")
else:
    print("Minor")

grade = int(input("Enter your grade: "))
if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
else:
    print("C")

x = int(input("Enter a number: "))
if x > 0:
    print("Positive")
elif x == 0:
    print("Zero")

if x < 0 and x % 2 == 0:
    print("Negative and even")

service_running = True
if service_running:
    print("Service is running")
else:
    print("Service is not running")

cpu_usage = 75
if cpu_usage > 80:
    print("High CPU usage")
elif cpu_usage > 50:
    print("Moderate CPU usage")
else:
    print("Low CPU usage")
'''

'''
####################################task2#####################################
password = input("Enter your password: ")
if len(password) < 8:
    print("Password is too short please enter a password with at least 8 characters")

else:
    print("Password is valid")
    if password == "admin123":
        print("login successful")
    else:
        print("login failed")

temperature = int(input("Enter the temperature in Celsius: "))
if temperature < 0:
    print("Freezing")
elif temperature < 10:
    print("Cold")
elif temperature < 20:
    print("Cool")
elif temperature < 30:
    print("Warm")
else:
    print("Hot")
'''

'''
#############looping########################
for i in range(5):
    print(f"Iteration {i}")

for i in range(1, 11):
    print(f"{i} squared is {i**2}")

for i in range(1, 6, 2):
    print(f"{i} cubed is {i**3}")

for letter in "Python":
    print(letter)

servers = ["Server1", "Server2", "Server3"]
for server in servers:
    print(f"Connecting to {server}...")

count = 0
while count < 5:
    print(f"Count is {count}")
    if count == 1:
        print("Count reached 1, continuing to next iteration.")
        count += 1
        continue
    if count == 4:
        print("Count reached 4, breaking the loop.")
        break
    
    count += 1
'''


#############task3########################
'''
for i in range(1, 11):
    print(f"{i}")

num = 1
while num <= 10:
    print(f"{num}")
    num += 1

files = ["app.log", "error.log", "data.txt", "config.yaml"]
for file in files:
    print(f"Processing {file}...")

    if file.endswith(".log"): #############%%%%%%%%%%%%%%%%
        print(f"{file} is a log file.")
'''

#########functions########################

'''
def greet(name):
    return f"Hello, {name}!"

greeting = greet("Abdelrahman")
print(greeting)

def add(a, b):
    return a + b
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
sum_result = add(num1, num2)
print(f"The sum of {num1} and {num2} is: {sum_result}")



def check_server(server_name):
    if server_name == "Server1":
        return "Server1 is running"
    elif server_name == "Server2":
        return "Server2 is down"
    else:
        return f"{server_name} status unknown"
    
server_name = ["Server1", "Server2", "Server3"]
for server in server_name:
    status = check_server(server)
    print(status)


def calculate_cpu_alert(cpu_usage):
    if cpu_usage > 80:
        return "High CPU usage"
    elif cpu_usage > 50:
        return "Moderate CPU usage"
    else:
        return "Low CPU usage"
    
cpu_usage = int(input("Enter CPU usage percentage: "))
alert = calculate_cpu_alert(cpu_usage)
print(alert)
'''

#########task4########################
'''
def welcome_message(name):
    return f"Welcome, {name}!"

message = welcome_message("Abdelrahman")
print(message)

def add_numbers(a, b):
    return a + b

add = add_numbers(5, 10)
print(f"The sum of 5 and 10 is: {add}")

def mark(grade):
    if grade >= 50:
        return "Pass"
    else:
        return "Fail"
    
grade = int(input("Enter your grade: "))
result = mark(grade)
print(f"You have: {result}")

def restart_service(service_name):
    return f"Restarting {service_name}..."

service = restart_service("nginx")
print(service)
'''

################lists,sets,tuples,dictionaries########################
'''
servers = ["Server1", "Server2", "Server3"]
print(servers[0]) # Server1
print(servers[-1]) # Server3
servers.append("Server4")
print(servers) # ['Server1', 'Server2', 'Server3', 'Server4']
servers.remove("Server2")
print(servers) # ['Server1', 'Server3', 'Server4']
servers[1] = "Server5"
print(servers) # ['Server1', 'Server5', 'Server4']
servers.pop() # removes last element
print(servers) # ['Server1', 'Server5']
print(len(servers)) # 2
servers.insert(1, "Server6")
print(servers) # ['Server1', 'Server6', 'Server5']

# Tubles are immutable like lists but cannot be changed after creation
ports = (80, 443, 22)
print(ports[0]) # 80
# you cannot do ports[0] = 8080 because tuples are immutable

# dictionaries are key-value pairs like JSON objects
server = {
    "name": "Server1",
    "ip": "192.168.1.1",
    "status": "running"
}
print(server["name"]) # Server1
print(server["ip"]) # 192.168.1.1
print(server["status"]) # running

server["status"] = "down"
print(server) # {'name': 'Server1', 'ip': '192.168.1.1', 'status': 'down'}

server["os"] = "Linux"
print(server) # {'name': 'Server1', 'ip': '192.168.1.1', 'status': 'down', 'os': 'Linux'}

for key, value in server.items():
    print(f"{key}: {value}")


# sets are unordered collections of unique elements 
unique_ports = {80, 443, 22, 80} # 80 is duplicated, but sets only store unique values
print(unique_ports) # {80, 443, 22}

servers= [
    {"name": "Server1", "ip": "192.168.1.1", "status": "running"},
    {"name": "Server2", "ip": "192.168.1.2", "status": "down"}
]

for server in servers:
    print(f"Server Name: {server['name']}, IP: {server['ip']}, Status: {server['status']}")
'''
#########task5########################
'''
servers = ["Server1", "Server2", "Server3"]
for server in servers:
    print(f"Connecting to {server}...")
    if server == "Server2":
        print(f"{server} is down, skipping...")
        continue
    print(f"{server} is running.")


self_dict = {
    "name": "Abdelrahman",
    "age": 22,
    "university": "Alexandria University",
    "GPA": 3.44,
    "track": "DevOps"
}

print(f"Name: {self_dict['name']}, Track: {self_dict['track']}")

mylist = [1, 1, 2, 2, 3, 4, 5, 4]
print(mylist)
unique_list = list(set(mylist)) ######## convert list to set to remove duplicates and then convert back to list
print(unique_list)
'''

#################file handling########################
'''
file = open("servers.txt", "r")
content = file.read()
print(content)
file.close() # close the file after reading to free up system resources


# using 'with' statement to automatically close the file after reading
with open("servers.txt", "r") as file:
    content = file.read()
    print(content) # no need to close the file when using 'with' statement

#with open("servers.txt", "a") as file: # append mode
#    file.write("\nServer5:192.168.1.4")

with open("servers.txt", "r") as file:
    content = file.read()
    print(content) 

with open("servers.txt") as file:
# default mode is read mode
    for line in file:
        print(line.strip()) # strip() removes the newline character at the end of each line


with open("servers.txt") as file:

    for server in file:
        server = server.strip()

        print(f"Checking {server}")

with open("app.log") as file:
    for line in file:
        if "ERROR" in line:
            print(f"Error found: {line.strip()}")
'''

###############task6########################
'''
with open("students.txt") as file:
    for student in file:
        student = student.strip()
        print(f"Student: {student}")

with open("logs.txt") as file:
    for line in file:
        if "ERROR" in line:
            print(f"Error found: {line.strip()}")

with open("servers.txt") as file:
    for server in file:
        server = server.strip()
        print(f"Checking {server}...")
'''

################exception handling########################
'''
# try means to try the code inside the block and if any error occurs it will go to except block and handle the error gracefully instead of crashing the program
try:
    number = int(input("Enter number: "))
    print(number)

except:
    print("Invalid input")

try:
    a = 10
    b = 0
    result = a / b
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")


try:
    x = int(input())
    print(10 / x)

#except (ValueError, ZeroDivisionError):
#    print("Invalid number or division by zero")

except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Division by zero is not allowed")


try:
    print("Reading file")

except:
    print("Error")

finally:
    print("Done")



try:
    with open("logs.txt") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found")



servers = ["web1", "web2", "db1"]

for server in servers:

    try:
        print(f"Connecting to {server}")

        # SSH Command

    except:
        print(f"Cannot connect to {server}")



age = 12

if age < 18:
    raise Exception("Age must be at least 18")

'''

#####################task7########################
'''
try:
    number = int(input("Enter a number: "))
    print(f"You entered: {number}")
except ValueError:
    print("Invalid input. Please enter a valid integer.")


try: 
    with open("non_existent_file.txt") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found.")


try: 
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print(f"The result of {num1} divided by {num2} is: {result}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
'''


###########Mdules, os,subprocess######################

'''
# famous modules in python are os, sys, subprocess, math, random, datetime, json, re, requests, pandas, numpy, matplotlib, seaborn, tensorflow, keras, flask, django
# os module is used to interact with the operating system like creating files, directories, running commands, etc.
# subprocess module is used to run shell commands from python script and get the output of the command
# json module is used to work with JSON data like parsing JSON, converting python objects to JSON, etc.
# pathlib module is used to work with file paths in a more object-oriented way and is available in python 3.4 and above
# reguests module is used to make HTTP requests like GET, POST, PUT, DELETE, etc. and is not available in standard library and needs to be installed using pip

import os
print(os.getcwd()) # get current working directory
print(os.listdir()) # list files and directories in current working directory
try:
    os.mkdir("test_dir") # create a new directory
except FileExistsError:
    print("Directory already exists")

print(os.path.exists("test_dir")) # check if directory exists

# run the following using wsl
#import subprocess
#subprocess.run(["ls"], shell=True) # run shell command ls to list files and directories in current working directory 
 


#import subprocess
#commads = ["ls", "pwd", "whoami"]
#for cmd in commads:
#    subprocess.run(cmd, shell=True) # run shell command and print the output to the console



#import subprocess
#result = subprocess.run(
#    ["df", "-h"], capture_output=True, text=True   
#)

#print(result.stdout) # print the output of the command



#import subprocess

#result = subprocess.run(
#    ["free", "-h"],
#    capture_output=True,
#    text=True
#)
#
#print(result.stdout)



#import subprocess

#result = subprocess.run(
#    ["uptime"],
#    capture_output=True,
#    text=True
#)

#print(result.stdout)
'''

###########reuests + json modules######################
'''
# after make pip install requests 
# expected output is 200 which means the request was successful
import requests

response = requests.get("https://api.github.com")

print(response.status_code)
print(response.text) # print the response body as text

data = response.json() # parse the response body as JSON
print(data) # print the parsed JSON data



response = requests.get("https://api.github.com")

if response.status_code == 200:
    print("Website is UP")

else:
    print("Website is DOWN")

'''

##########task8########################
import requests

servers = [
    "https://google.com",
    "https://github.com",
    "https://example.com",
    "https://nonexistentwebsite12345.com"
]
for server in servers:
    try:
        response = requests.get(server)
        if response.status_code == 200:
            print(f"{server} is UP")
        else:
            print(f"{server} is DOWN")
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to {server}: {e}")


