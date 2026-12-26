import os

dir_path = r'C:\Users\dariu\Documents\nam_ir\nam\amp\Headfirst_Double_Dirty_Shirley'

renamed_count = 0
for filename in os.listdir(dir_path):
    if filename.endswith(".nam") and "HF DDS" in filename:
        new_filename = filename.replace("HF DDS", "ds")
        old_path = os.path.join(dir_path, filename)
        new_path = os.path.join(dir_path, new_filename)
        os.rename(old_path, new_path)
        print(f"Renamed: '{filename}' -> '{new_filename}'")
        renamed_count += 1

print(f"\nTotal files renamed: {renamed_count}")
