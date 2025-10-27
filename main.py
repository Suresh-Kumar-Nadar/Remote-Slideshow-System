import os
import requests
import time
import cv2
import shutil
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from threading import Thread

# === Config ===
base_url = "https://digimozo.com/indiagatefoods/delhi/file-list.php"
#base_url = "http://localhost:3000/index.php"
main_folder = "downloaded_images"
old_folder = os.path.join(main_folder, "old_pics")
refresh_interval = 120  # 30 minutes
display_duration = 10    # seconds
max_images = 5           # max images to display

# === Setup folders ===
os.makedirs(main_folder, exist_ok=True)
os.makedirs(old_folder, exist_ok=True)

# === Fetch + Manage Images ===
def fetch_and_manage_images():
    print(" Fetching image links and managing folders...")

    current_images = set(os.listdir(main_folder)) - {"old_pics"}
    new_images = []

    try:
        response = requests.get(base_url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            links = soup.find_all("a")

            for link in links:
                href = link.get("href")
                if href and href.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    image_name = os.path.basename(href)
                    image_url = urljoin(base_url, href)
                    image_path = os.path.join(main_folder, image_name)

                    # If not already downloaded
                    if image_name not in current_images:
                        img_response = requests.get(image_url)
                        if img_response.status_code == 200:
                            with open(image_path, "wb") as f:
                                f.write(img_response.content)
                            print(f"New image downloaded: {image_name}")
                            new_images.append(image_name)
                        else:
                            print(f"Failed to download {image_name}")
    except Exception as e:
        print("❗ Error fetching images:", e)

    # Refresh image list
    current_images = sorted(
        [f for f in os.listdir(main_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif'))],
        key=lambda f: os.path.getmtime(os.path.join(main_folder, f)),
        reverse=True
    )

    # Move extras to old_pics if > max_images
    while len(current_images) > max_images:
        move_img = current_images.pop()
        shutil.move(os.path.join(main_folder, move_img), os.path.join(old_folder, move_img))
        print(f"Moved to old_pics: {move_img}")

    # If not enough new images, bring recent ones from old_pics
    if len(current_images) < max_images:
        needed = max_images - len(current_images)
        old_images = sorted(
            [f for f in os.listdir(old_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif'))],
            key=lambda f: os.path.getmtime(os.path.join(old_folder, f)),
            reverse=True
        )

        for i in range(min(needed, len(old_images))):
            restore_img = old_images[i]
            shutil.move(os.path.join(old_folder, restore_img), os.path.join(main_folder, restore_img))
            current_images.insert(0, restore_img)
            print(f"Restored from old_pics: {restore_img}")

    return current_images

# === Background Thread for periodic fetching ===
current_slideshow_images = fetch_and_manage_images()

def periodic_fetcher():
    global current_slideshow_images
    while True:
        time.sleep(refresh_interval)
        current_slideshow_images = fetch_and_manage_images()

Thread(target=periodic_fetcher, daemon=True).start()

# === Slideshow Display ===
cv2.namedWindow("Slideshow", cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty("Slideshow", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

while True:
    for image_file in current_slideshow_images:
        image_path = os.path.join(main_folder, image_file)
        image = cv2.imread(image_path)

        if image is None:
            print(f"Couldn't read {image_file}")
            continue

        cv2.imshow("Slideshow", image)
        key = cv2.waitKey(display_duration * 1000)

        if key == ord('q'):
            print("Exiting slideshow...")
            cv2.destroyAllWindows()
            exit()

