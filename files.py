import os
# r = read
# w = write
# a = append
# x = create

# Read - error if file does not exist

f = open("names.txt", "r")
#print(f.read())
# print(f.read(4))

# print(f.readline())
# print(f.readline())

# for line in f:
#     print(line)

# f.close()

try:
    f = open("names.txt", "r")
    print(f.read())
except:
    print("The file does not exist")
finally:
    f.close()

    # Append - creates a file if it does not exist
    f = open("names.txt", "a")
    f.write("\nMark")
    f.close()

    f = open("names.txt", "r")
    print(f.read())
    f.close()

    # Write(overwrites the file)

    f = open("context.txt", "w")
    f.write("I deleted all of the context")
    f.close()

    f = open("context.txt", "r")
    print(f.read())
    f.close()

    # Two ways to create a new file

    # Opens a file for writing, creates the file if it does not exist
    f = open("name_list.txt", "w")
    f.close()

    #creates teh specified file but returns an error if the file exists
    if not os.path.exists("example.txt"):
        f = open("example.txt", "x")
    else:
        print("The file already exists")
    f.close()

    # Delete a file
    # avoid an error if the file does not exist
    if os.path.exists("example.txt"):
        os.remove("example.txt")
    else:
        print("The file does not exist")
        f.close()

        with open("more_names.txt", "r") as f:
            content = f.read()

            with open("names.txt", "w") as f:
                f.write(content)
           