import os

file_path = "data.json"

# Check if file exists and is writable
if os.path.exists(file_path):
    print(f"✅ File {file_path} exists")
    if os.access(file_path, os.W_OK):
        print("✅ File is writable")
    else:
        print("❌ File is NOT writable")
else:
    print("❌ File does NOT exist")
