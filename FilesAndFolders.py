import os
import shutil

import send2trash

print(os.getcwd())
print(os.listdir())

# shutil.move("/Users/srinivasansakthivel/Desktop/test file.txt", "/Users/srinivasansakthivel/PycharmProjects/PythonLearning")
# shutil.move("/Users/srinivasansakthivel/PycharmProjects/PythonLearning/test file.txt", "/Users/srinivasansakthivel/Desktop")

#To remove a particular file from the specified location
# os.unlink("/Users/srinivasansakthivel/Desktop/test file.txt")

# os.rmdir("/Users/srinivasansakthivel/Desktop/Test")

# shutil.rmtree("/Users/srinivasansakthivel/Desktop/Test")

# send2trash.send2trash("/Users/srinivasansakthivel/Desktop/Test_file")

# print(os.walk("/Users/srinivasansakthivel/Desktop/"))

for folder, subfolders, files in os.walk("/Users/srinivasansakthivel/Desktop"):
    print(f"Current looking at {folder}")
    print("\n")
    for subfolder in subfolders:
        print(f"Subfolder: {subfolder}")
        print("\n")
        print("The available files are : ")
        for f in files:
            print(f"file: {f}")
    print("\n")