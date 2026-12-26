import os

dir_path = r'C:\Users\dariu\Documents\nam_ir\nam\amp\Orange_Rockerverb_MK3'

renamed_count = 0
for filename in os.listdir(dir_path):
    if filename.endswith(".nam"):
        new_filename = filename.replace(" - Canov+Arnold", "").replace("Canov+Arnold", "").strip()
        if not new_filename.endswith(".nam"):
            new_filename += ".nam"
        if new_filename != filename:
            old_path = os.path.join(dir_path, filename)
            new_path = os.path.join(dir_path, new_filename)
            os.rename(old_path, new_path)
            print(f"Renamed: '{filename}' -> '{new_filename}'")
            renamed_count += 1

print(f"\nTotal files renamed: {renamed_count}")
