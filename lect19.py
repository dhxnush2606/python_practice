# f = open("data.txt","r")
# content=f.read()
# print(content)
# f.close()

# ---------------------------------------------------------

# with open("data.txt","w+") as f :
#     f.write("my name is dhanushvanniyar\n")
#     f.write("currently in 3rd sem BCA\n")
#     f.write("today i am learning about file i/o")

# f = open("data.txt","r")
# content = f.read()
# print(content)
# f.close()

# --------------------------------------------------------------

# try :
#     name = (input("enter the file name :"))
#     f = open(f"{name}","r")
#     content = f.read()
#     print(content)
#     f.close()

# except FileNotFoundError :
#     print("file not found")

# ----------------------------------------------------------

# with open("quote.txt","w") as f :
#     f.write("champions aren't made by doing extraordinary things,")
#     f.write("they are made by doing ordinary things extraordinary well")

# file = open("quote.txt","r") 
# content = file.read()
# print(content)
# file.close()

# ----------------------------------------------------------------------------

# file = open("data.txt","a")
# file.write("new line\n")
# file.close()

# -------------------------------------------------------

#to count the string in a single line  

# file = open("data.txt","r")
# content = len(file.readline())
# print(content)
# file.close()


# ------------------------------------------------------

# # to count the total lines in the file 

# file = open("data.txt","r")
# content = file.readlines()
# print(len(content))
# file.close()

# ----------------------------------------------------------

# counting the total words in the file 

# file = open ("data.txt","r")
# content = file.read()
# count =content.split()
# print(len(count))
# file . close()

# -------------------------------------------------

#read all content from a data.txt and write it into copy.txt . use with blocks .
# handle the case where the soure is missing . 

# try :
#     with open ("data.txt","r") as f :
#         content = f.read()

#     with open ("copy.txt","w") as file : 
#         file.write(content)

# except FileNotFoundError :
#     print("file not found")

# finally : 
#     print("thanks for using ")

# ---------------------------------------------------------------


notes = []

while True :
    n = str(input("enter the notes : "))
    if n == "quit" :
        break 

    notes.append(n + "\n")

with open ("notes.txt","a") as f :
   content =  f.writelines(notes)

with open ("notes.txt","r") as file :
    number = 1
    for line in file :
        print(number,".", line.strip())
        number = number+1
    
    