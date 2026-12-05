# str1 = "apna"
# str2 = "college"
# final_str = str1+" "+str2
# print(final_str)
# print(len(final_str))
# print(len(str1))
# print(len(str2))

# INDEXINGS

# str = "apna college"
# ch = str[10]
# print(ch)

# SLICING

# str = "apna college"
# print(str[5:len(str)]) #anothr way str[5:]
# print(str[ :4])  #another way str[0:4]

# negative index(slicing)
# str = "apple"
# print(str[ -5:-2])

# STRING FUNCTIONS

str = "i am studying python from ApnaCollege"
str2 = "i like to like this like this only"
str2 = str2.capitalize() #now modified the str2
print(str.endswith("ege"))  # returns true if strings ends with substr
print(str.endswith("app"))
print(str.capitalize())#don't change string permanently
print(str) # string remains same 
print(str.replace("python","sql"))
print(str2.find("like"))
print(str.find("Q"))   # IF NOT PRESENT THEN RETURN -1
print(str2.count("like"))
print(str2)



