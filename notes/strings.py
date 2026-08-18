# Strings
# sequence of characeters wrapped inside '',"", """ """
# Immutable

greet = "Hello"
name = "Ravi"
college = "ATME" 
place = "Mysore"
job = "Developer"
salary = 100
has_degree = False
is_college_open = True
is_single = False
# print(name)

# Operations on strings
# fstring - {expression}
# statements - actions
# expressions
# syntax
# f"Hello my name is {name} and my age {age}"

my_intro_statmt = f"{greet}, my name is {name} and studied in {college} and I live in {place} and my prefession is {job} and my salary is {salary}"


# indexing +, - indexig
# str[index]

# print("Hello ACUBE"[0])
# print("Hello ACUBE"[1])
# print("Hello ACUBE"[4])

# first_char = "Hello World"[0]
# lastt_char = "Hello World"[-1]

# print(lastt_char)


# "Hello World"[0] = "Z"
# first_char[0] = "Z"

# print(first_char)


# slicing
# str[start:stop:step]
# start is included
# stop index is not included
greet = "Hello ACUBE"

print(greet[2:]) #start to end of the string
print(greet[2:7]) # start to stop index
print(greet[:7]) #from start to mentioned index
print(greet[:]) #from start to end
print(greet[::2]) #from start to end with step 2 
print(greet[::-1]) #reverse string