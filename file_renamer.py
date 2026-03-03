import os

folder = input("Enter the folder path to rename files: ")
files = os.listdir(folder)

print("\nPreview of changes: ")
for count, filename in enumerate(files, start=1):
    new_name = f"{count:03}_{filename}"
    print(f"Rename: {filename} -> {new_name}")

confirm = input("/nProceed with renaming? (yes/no): ")

if confirm == "yes":
    for count, filename in enumerate(files, start=1):
        new_name = f"{count:03}_{filename}"
        old_path = os.path.join(folder, filename)
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)
        print(f"Rename: {filename} -> {new_name}")
    print("\nAll files renamed successfully!")
else:
    print("Cancelled. No files were changed.")
    
