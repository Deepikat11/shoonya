from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import os
import requests
import time
import zipfile
import shutil

# all configurations
page_url = "https://shoonya.com/api-documentation#symbolmaster"
download_folder = "C:/Users/Thota/Desktop/Shoonya_Symbols"  # give your own path where ZIPs will be stored
final_csv_folder = "C:/Users/Thota/Desktop/SymbolMasterCSVs"  # give your own path where the final csv extracted files shld be there
os.makedirs(download_folder, exist_ok=True)
os.makedirs(final_csv_folder, exist_ok=True)

# selenium
options = webdriver.ChromeOptions()
options.add_argument("--headless")  #the webpages doesnt open on your screen when u run the code u can remove this if u want to see the webpage
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# open the web page
driver.get(page_url)
time.sleep(5)  # wait for scripts to load

# here we are using tag name to identify all anchor tags coz tht where we get the links and extract all links ending with .zip
links = driver.find_elements(By.TAG_NAME, "a")
zip_urls = [link.get_attribute("href") for link in links if link.get_attribute("href") and link.get_attribute("href").endswith(".zip")]
driver.quit()

print(f"Found {len(zip_urls)} ZIP files: {zip_urls}")

# processing each zip file
for url in zip_urls:
    zip_name = os.path.basename(url)
    zip_path = os.path.join(download_folder, zip_name)

    # downloading the zip files
    print(f"Downloading {zip_name}...")
    r = requests.get(url)
    with open(zip_path, "wb") as f:
        f.write(r.content)
    print(f"Saved: {zip_path}")

    # Extracting the zip files
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(download_folder)
        print(f"Extracted: {zip_name}")

        # Locate and move TXT/CSV
        for extracted_file in zip_ref.namelist():
            if extracted_file.endswith((".txt", ".csv")):
                src = os.path.join(download_folder, extracted_file)
                dest = os.path.join(final_csv_folder, os.path.basename(extracted_file))

                # If already exists, overwrite
                if os.path.exists(dest):
                    os.remove(dest)

                shutil.move(src, dest)
                print(f"Moved: {dest}")

print("All ZIPs downloaded, extracted, and files copied successfully!")

