import os

dir_path = r'C:\Users\dariu\Documents\nam_ir\nam\amp\Friedman_BE-100'

mapping = {
    'BE100 - BE - GAIN 1.nam': 'be100-g1.nam',
    'BE100 - BE - GAIN 2.nam': 'be100-g2.nam',
    'BE100 - BE - GAIN 3.nam': 'be100-g3.nam',
    'BE100 - BE - GAIN 4.nam': 'be100-g4.nam',
    'BE100 - BE - GAIN 5.nam': 'be100-g5.nam',
    'BE100 - BE - GAIN 6.nam': 'be100-g6.nam',
    'BE100 - BE - GAIN 7.nam': 'be100-g7.nam',
    'BE100 - BE - GAIN 8.nam': 'be100-g8.nam',
    'BE100 - BE - GAIN 9.nam': 'be100-g9.nam',
    'BE100 - BE - GAIN MAX.nam': 'be100-gmax.nam',
    'BE100 - HBE FAT - GAIN 1.nam': 'be100-hbe-g1.nam',
    'BE100 - HBE FAT - GAIN 2.nam': 'be100-hbe-g2.nam',
    'BE100 - HBE FAT - GAIN 3.nam': 'be100-hbe-g3.nam',
    'BE100 - HBE FAT - GAIN 4.nam': 'be100-hbe-g4.nam',
    'BE100 - HBE FAT - GAIN 5.nam': 'be100-hbe-g5.nam',
    'BE100 - HBE FAT - GAIN 6.nam': 'be100-hbe-g6.nam',
    'BE100 - HBE FAT - GAIN 7.nam': 'be100-hbe-g7.nam',
    'BE100 - HBE FAT - GAIN 8.nam': 'be100-hbe-g8.nam',
    'BE100 - HBE FAT - GAIN 9.nam': 'be100-hbe-g9.nam',
    'BE100 - HBE FAT - GAIN MAX.nam': 'be100-hbe-gmax.nam',
    'IBANEZ TS808 BOOST .nam': 'be100-ts808.nam'
}

for old_name, new_name in mapping.items():
    old_file = os.path.join(dir_path, old_name)
    new_file = os.path.join(dir_path, new_name)
    if os.path.exists(old_file):
        os.rename(old_file, new_file)
        print(f"Renamed: '{old_name}' -> '{new_name}'")
    else:
        print(f"Not found: '{old_name}'")
