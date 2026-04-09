# # import requests
# # import os
# # import zipfile
# # import time

# # BASE_FOLDER = "ncert_data"
# # os.makedirs(BASE_FOLDER, exist_ok=True)


# # import requests

# # def download_zip(url, save_path):
# #     session = requests.Session()

# #     headers = {
# #         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
# #         "Accept": "*/*",
# #         "Accept-Language": "en-US,en;q=0.9",
# #         "Connection": "keep-alive",
# #         "Referer": "https://ncert.nic.in/"
# #     }

# #     try:
# #         with session.get(url, headers=headers, stream=True, timeout=30) as r:
# #             r.raise_for_status()

# #             with open(save_path, "wb") as f:
# #                 for chunk in r.iter_content(8192):
# #                     if chunk:
# #                         f.write(chunk)

# #         print(f"✅ Downloaded: {save_path}")
# #         return True

# #     except Exception as e:
# #         print(f"❌ Failed to download {url}: {e}")
# #         return False

# # def extract_zip(zip_path, extract_to):
# #     try:
# #         with zipfile.ZipFile(zip_path, 'r') as zip_ref:
# #             zip_ref.extractall(extract_to)

# #         print(f" Extracted: {extract_to}")
# #         return True

# #     except zipfile.BadZipFile:
# #         print(f" Bad ZIP file: {zip_path}")
# #         return False

# #     except Exception as e:
# #         print(f" Extraction error: {e}")
# #         return False


# # #  ADD YOUR BOOK LINKS HERE
# # books = [
# #     {
# #         "class": 1,
# #         "subject": "maths",
# #         "name": "joyful_mathematics",
# #         "zip_url": "https://ncert.nic.in/textbook/pdf/aejm1dd.zip"
# #     }
# # ]


# # for book in books:
# #     folder_name = f"class{book['class']}_{book['subject']}_{book['name']}"
# #     book_folder = os.path.join(BASE_FOLDER, folder_name)
# #     os.makedirs(book_folder, exist_ok=True)

# #     zip_path = os.path.join(book_folder, "book.zip")

# #     print(f"\nProcessing: {folder_name}")

# #     # Step 1: Download ZIP
# #     success = download_zip(book["zip_url"], zip_path)

# #     if not success:
# #         print(" Skipping this book...\n")
# #         continue

# #     time.sleep(2)  # prevent blocking

# #     # Step 2: Extract ZIP
# #     extracted = extract_zip(zip_path, book_folder)

# #     # Step 3: Delete ZIP only if extraction worked
# #     if extracted and os.path.exists(zip_path):
# #         os.remove(zip_path)
# #         print(" Deleted ZIP file")

# #     print(" Done\n")


 
from playwright.sync_api import sync_playwright
import os
import zipfile
import time 

BASE_FOLDER = "ncert_data"
os.makedirs(BASE_FOLDER, exist_ok=True)


def download_zip_browser(url, save_path):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        try:
            print(f"🌐 Downloading: {url}")

            # Navigate to a blank page first
            page.goto("about:blank")

            # Use expect_download() — this is the correct way to handle file downloads
            with page.expect_download(timeout=60000) as download_info:
                # Inject a click on a temporary <a> tag to trigger the download
                page.evaluate(f"""
                    const a = document.createElement('a');
                    a.href = '{url}';
                    a.download = '';
                    document.body.appendChild(a);
                    a.click();
                """)

            download = download_info.value
            print(f"📥 Download started: {download.suggested_filename}")

            download.save_as(save_path)
            print(f"✅ Saved: {save_path}")

            browser.close()
            return True

        except Exception as e:
            print(f"❌ Browser download failed: {e}")
            browser.close()
            return False


def extract_zip(zip_path, extract_to):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        print(f"📂 Extracted: {extract_to}")
        return True
    except Exception as e:
        print(f"❌ Extraction failed: {e}")
        return False


books = [

    # Class 1
    {"class": 1, "subject": "maths", "name": "joyful_mathematics", "zip_url": "https://ncert.nic.in/textbook/pdf/aejm1dd.zip"},

    # Class 2
    {"class": 2, "subject": "maths", "name": "maths", "zip_url": "https://ncert.nic.in/textbook/pdf/bejm1dd.zip"},

    # Class 3
    {"class": 3, "subject": "maths", "name": "maths", "zip_url": "https://ncert.nic.in/textbook/pdf/cemm1dd.zip"},
    {"class": 3, "subject": "evs", "name": "evs", "zip_url": "https://ncert.nic.in/textbook/pdf/ceev1dd.zip"},

    # Class 4
    {"class": 4, "subject": "maths", "name": "maths", "zip_url": "https://ncert.nic.in/textbook/pdf/demm1dd.zip"},
    {"class": 4, "subject": "evs", "name": "evs", "zip_url": "https://ncert.nic.in/textbook/pdf/deev1dd.zip"},

    # Class 5
    {"class": 5, "subject": "maths", "name": "maths", "zip_url": "https://ncert.nic.in/textbook/pdf/eemm1dd.zip"},
    {"class": 5, "subject": "evs", "name": "evs", "zip_url": "https://ncert.nic.in/textbook/pdf/eeev1dd.zip"},

    # Class 6
    {"class": 6, "subject": "maths", "name": "maths", "zip_url": "https://ncert.nic.in/textbook/pdf/fegp1dd.zip"},
    {"class": 6, "subject": "science", "name": "science", "zip_url": "https://ncert.nic.in/textbook/pdf/fecu1dd.zip"},
    {"class": 6, "subject": "social", "name": "social", "zip_url": "https://ncert.nic.in/textbook/pdf/fees1dd.zip"},

    # Class 7
    {"class": 7, "subject": "maths", "name": "part1", "zip_url": "https://ncert.nic.in/textbook/pdf/gegp1dd.zip"},
    {"class": 7, "subject": "maths", "name": "part2", "zip_url": "https://ncert.nic.in/textbook/pdf/gegp2dd.zip"},
    {"class": 7, "subject": "social", "name": "part1", "zip_url": "https://ncert.nic.in/textbook/pdf/gees1dd.zip"},
    {"class": 7, "subject": "social", "name": "part2", "zip_url": "https://ncert.nic.in/textbook/pdf/gees2dd.zip"},
    {"class": 7, "subject": "science", "name": "science", "zip_url": "https://ncert.nic.in/textbook/pdf/gecu1dd.zip"},

    # Class 8
    {"class": 8, "subject": "maths", "name": "maths", "zip_url": "https://ncert.nic.in/textbook/pdf/hegp1dd.zip"},
    {"class": 8, "subject": "science", "name": "science", "zip_url": "https://ncert.nic.in/textbook/pdf/hecu1dd.zip"},
    {"class": 8, "subject": "social", "name": "social", "zip_url": "https://ncert.nic.in/textbook/pdf/hees1dd.zip"},

    # Class 9
    {"class": 9, "subject": "maths", "name": "maths", "zip_url": "https://ncert.nic.in/textbook/pdf/iemh1dd.zip"},
    {"class": 9, "subject": "social", "name": "geo", "zip_url": "https://ncert.nic.in/textbook/pdf/iess1dd.zip"},
    {"class": 9, "subject": "social", "name": "economics", "zip_url": "https://ncert.nic.in/textbook/pdf/iess2dd.zip"},
    {"class": 9, "subject": "social", "name": "history", "zip_url": "https://ncert.nic.in/textbook/pdf/iess3dd.zip"},
    {"class": 9, "subject": "social", "name": "civics", "zip_url": "https://ncert.nic.in/textbook/pdf/iess4dd.zip"},

    # Class 10
    {"class": 10, "subject": "maths", "name": "maths", "zip_url": "https://ncert.nic.in/textbook/pdf/jemh1dd.zip"},
    {"class": 10, "subject": "science", "name": "science", "zip_url": "https://ncert.nic.in/textbook/pdf/jesc1dd.zip"},
    {"class": 10, "subject": "social", "name": "geo", "zip_url": "https://ncert.nic.in/textbook/pdf/jess1dd.zip"},
    {"class": 10, "subject": "social", "name": "economics", "zip_url": "https://ncert.nic.in/textbook/pdf/jess2dd.zip"},
    {"class": 10, "subject": "social", "name": "history", "zip_url": "https://ncert.nic.in/textbook/pdf/jess3dd.zip"},
    {"class": 10, "subject": "social", "name": "civics", "zip_url": "https://ncert.nic.in/textbook/pdf/jess4dd.zip"},
]

 

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(accept_downloads=True)
    page = context.new_page()

    for book in books:
        subject = book['subject'].lower()

        folder_name = f"class{book['class']}_{subject}_{book['name']}"
        subject_folder = os.path.join(BASE_FOLDER, subject)
        os.makedirs(subject_folder, exist_ok=True)

        book_folder = os.path.join(subject_folder, folder_name)
        os.makedirs(book_folder, exist_ok=True)

        # ✅ Skip if already downloaded
        if os.listdir(book_folder):
            print(f"⏭ Already exists, skipping: {folder_name}\n")
            continue

        zip_path = os.path.join(book_folder, "book.zip")

        print(f"\n📘 Processing: {folder_name}")

        try:
            print(f"🌐 Downloading: {book['zip_url']}")
            page = context.new_page()  # open a new page for each download
            page.goto("about:blank")

            with page.expect_download(timeout=60000) as download_info:
                page.evaluate(f"""
                    const a = document.createElement('a');
                    a.href = '{book['zip_url']}';
                    a.download = '';
                    document.body.appendChild(a);
                    a.click();
                """)

            download = download_info.value
            print(f"📥 Download started: {download.suggested_filename}")

            download.save_as(zip_path)
            print(f"✅ Saved: {zip_path}")

        except Exception as e:
            print(f"❌ Download failed: {e}")
            print("⏭ Skipping...\n")
            continue

        time.sleep(2)  # prevent blocking

        extracted = extract_zip(zip_path, book_folder)

        if extracted and os.path.exists(zip_path):
            os.remove(zip_path)
            print("🗑 Deleted ZIP")

        print("✅ Done\n")

    browser.close()