import sys

def get_files_directory():
    argvs = sys.argv

    result = None
    for i in range(len(argvs)):
        if argvs[i] == '--directory' and i < len(argvs) - 1:
            result = argvs[i + 1]
    return result