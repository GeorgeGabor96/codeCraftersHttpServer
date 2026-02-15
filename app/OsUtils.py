import os

def get_file_content(directory, filename):
    filepath = os.path.join(directory, filename)

    result = None

    try:
        with open(filepath) as f:
            result = f.read()
    except:
        pass

    return result

def write_file(directory, filename, data) -> bool:
    os.makedirs(directory, exist_ok=True)

    filepath = os.path.join(directory, filename)
    result = True
    try:
        with open(filepath, 'w') as f:
            f.write(data)
    except:
        result = False
    return result
