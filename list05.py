# list05.py
import os
import sys

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage:  list05.py <root_folder>")
        sys.exit(1)

    root_folder = sys.argv[1]

    if not os.path.exists(root_folder):
        print(f"{root_folder} does not exist.")
        sys.exit(1)

    # Print every folder and sub-folder under root_folder
    for dirpath, dirnames, filenames in os.walk(root_folder):
        print(dirpath)

if __name__ == "__main__":
    main()
