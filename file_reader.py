import os

def read_image_file(filename: str):
    # DANGEROUS: User controls 'filename' and can use "../" to read arbitrary system files
    filepath = os.path.join('/var/www/images', filename)
    with open(filepath, 'r') as f:
        return f.read()
