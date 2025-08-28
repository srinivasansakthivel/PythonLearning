import zipfile

for i in range(2):
    f = open(f"new_file{i}.txt", "w+")
    f.write("First Line")
    f.close()

comp_file = zipfile.ZipFile('comp_file.zip', 'w')
comp_file.write('new_file0.txt',compress_type=zipfile.ZIP_DEFLATED)
comp_file.write('new_file1.txt',compress_type=zipfile.ZIP_DEFLATED)
comp_file.close()

zip_obj = zipfile.ZipFile('comp_file.zip','r')
zip_obj.extractall("/Users/srinivasansakthivel/PycharmProjects/PythonLearning")

