import os
def write_file():
    with open('file.xsls','w') as f:
        f.write('hello,world!')
write_file()
def read_file():
    with open('file.xsls','r') as f:
        print(f.read())
read_file()
def append_file():
    with open('file.xsls','a') as f:
        f.write('\nThis file is appended!!!!')
append_file()