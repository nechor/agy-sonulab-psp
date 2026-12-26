import os

dir_path = r'C:\Users\dariu\Documents\nam_ir\nam\amp\Orange_Rockerverb_MK3'

mapping = {
    'or-Clean.nam': 'or-clean.nam',
    'or-Crunch G5.nam': 'or-crunch-g5.nam',
    'or-Higain G5 + Fortin TS808.nam': 'or-higain-g5-ts808.nam',
    'or-Higain G6 + TI Boost.nam': 'or-higain-g6-tiboost.nam',
    'or-Higain G7.nam': 'or-higain-g7.nam',
    'or-Jim-Root.nam': 'or-jim-root.nam',
    'or-Rock G6.nam': 'or-rock-g6.nam'
}

for old_name, new_name in mapping.items():
    old_file = os.path.join(dir_path, old_name)
    new_file = os.path.join(dir_path, new_name)
    if os.path.exists(old_file):
        os.rename(old_file, new_file)
        print(f"Renamed: '{old_name}' -> '{new_name}'")
    else:
        print(f"File not found: '{old_name}'")
