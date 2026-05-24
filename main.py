import os

directory = input("Enter the absolute path of your parent folder: ")
assets = input("Enter the name of your assets folder: ")
assets = os.path.join(directory, assets)

files = os.listdir(directory)

files_to_move = (
    ".png", ".jpg", ".jpeg", ".gif", ".bmp",
    ".mp4",
    ".ogg", ".wav", ".mp3", ".flac"
)

for file in files:
    print(file)

    if file.endswith(files_to_move):
        old_path = os.path.join(directory, file)
        new_path = os.path.join(assets, file)

        os.rename(old_path, new_path)