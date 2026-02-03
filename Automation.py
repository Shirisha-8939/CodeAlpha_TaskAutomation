import os
import shutil
import re
import requests

def move_jpg_files():
    source_folder = input("Enter source folder path: ")
    target_folder = input("Enter destination folder path: ")

    if not os.path.exists(target_folder):
        os.mkdir(target_folder)

    moved_count = 0

    for file in os.listdir(source_folder):
        if file.endswith(".jpg"):
            shutil.move(
                os.path.join(source_folder, file),
                os.path.join(target_folder, file)
            )
            moved_count += 1

    print(f"\n✅ {moved_count} JPG file(s) moved successfully.")

def extract_email_addresses():
    input_file = input("Enter input text file name: ")
    output_file = input("Enter output file name: ")

    with open(input_file, "r") as file:
        text = file.read()

    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, text)

    with open(output_file, "w") as file:
        for email in set(emails):
            file.write(email + "\n")

    print(f"\n✅ {len(set(emails))} email address(es) extracted and saved.")


def scrape_webpage_title():
    url = input("Enter webpage URL: ")

    response = requests.get(url)

    if response.status_code == 200:
        match = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE)

        title = match.group(1) if match else "Title not found"

        with open("webpage_title.txt", "w") as file:
            file.write(title)

        print("\n✅ Webpage title saved successfully.")
        print("📄 File Name: webpage_title.txt")
    else:
        print("\n❌ Unable to access the webpage.")

print("\n====== TASK AUTOMATION MENU ======")
print("1. Move all JPG files")
print("2. Extract email addresses from a text file")
print("3. Scrape webpage title")
print("=================================")

choice = input("Enter your choice (1 / 2 / 3): ")

if choice == "1":
    move_jpg_files()
elif choice == "2":
    extract_email_addresses()
elif choice == "3":
    scrape_webpage_title()
else:
    print("\n❌ Invalid choice. Please select 1, 2, or 3.")