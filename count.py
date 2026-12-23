import sys


def count(path):
    f = open(path)
    lines = f.read().split("\n")
    return len(lines)


try:
    print(count(sys.argv[1]))
except:
    pass
