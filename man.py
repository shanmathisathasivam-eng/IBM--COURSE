
from PIL import Image
import hashlib
import os

print("DIGITAL MULTIMEDIA FORENSICS")
print("----------------------------")

file_path = input("Enter image path: ")

if os.path.exists(file_path):
    img = Image.open(file_path)

    print("\nImage Analysis Report")
    print("File Name:", os.path.basename(file_path))
    print("Image Format:", img.format)
    print("Image Size:", img.size)
    print("Image Mode:", img.mode)

    with open(file_path, "rb") as f:
        data = f.read()
        hash_value = hashlib.sha256(data).hexdigest()

    print("SHA-256 Hash:", hash_value)
    print("\nAnalysis Completed Successfully!")

else:
    print("Error: Image file not found!")
