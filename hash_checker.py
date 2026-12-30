import hashlib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(BASE_DIR, "test_folder")

print("Searching folder:", FOLDER)

if not os.path.exists(FOLDER):
    print("ERROR: test_folder does not exist!")
    exit()

def hash_file(path):
    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except (FileNotFoundError, PermissionError, OSError) as e:
        print(f"Error reading {path}: {e}")
        return None


def scan_folder():
    hashes = {}

    for filename in sorted(os.listdir(FOLDER)):
        path = os.path.join(FOLDER, filename)

        if os.path.isfile(path):
            file_hash = hash_file(path)

            if file_hash:
                hashes[filename] = file_hash
                print(f"{filename}: {file_hash}")

    return hashes


print("===== SHA-256 FILE INTEGRITY CHECKER =====")

print("\nFirst Scan:")
old_hashes = scan_folder()

input("\nModify a file in test_folder and press Enter to continue...")

print("\nSecond Scan:")
new_hashes = scan_folder()

print("\n===== INTEGRITY REPORT =====")

for filename, new_hash in new_hashes.items():

    if filename not in old_hashes:
        print(f"{filename}: NEW FILE")

    elif old_hashes[filename] != new_hash:
        print(f"{filename}: FILE MODIFIED!")

    else:
        print(f"{filename}: UNCHANGED")

for filename in old_hashes:
    if filename not in new_hashes:
        print(f"{filename}: FILE DELETED!")
