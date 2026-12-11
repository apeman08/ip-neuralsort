import mmap

with open("test.txt", "r+b") as file:
    with mmap.mmap(file.fileno(), 0) as mm:
        print(mm.readline())

file.close()
mm.close()