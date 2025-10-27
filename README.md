
# Automated Remote Image Slideshow System

A Python application that automatically fetches images from a remote server, organizes them locally, and displays them in a fullscreen slideshow. This system is great for digital signage, event displays, or automated advertising screens that need to update content regularly.

---

## Features

✅ Automatic Image Fetching  
- Connects to a remote PHP or HTML page with links to image files.  
- Downloads new images automatically and saves them in a local folder.  

✅ Smart Folder Management  
- Keeps only a set number of recent images, which can be adjusted.  
- Moves older images to an `old_pics` folder automatically.  
- If there are fewer than the required number of images, it restores older ones from the archive.

✅ Fullscreen Slideshow Display  
- Displays downloaded images in fullscreen using OpenCV.  
- Each image is shown for a set duration that can be adjusted.  
- Press `q` to exit .

✅ Background Auto-Refresh  
- A background thread runs continuously to check for new images every few minutes, with an adjustable interval.  
- Automatically updates the slideshow when new images are added on the server.

---

## Requirements

Make sure you have the following installed:

```bash
pip install requests beautifulsoup4 opencv-python
``` 

Dummy php backend to send a href tag to test the app's fetching the correct url (assets are deployed in s3 bucket) . 

```bash
php -S localhost:3000
```
Now , run the application using , 

```bash
python main.py
```
## Demo HTML / PHP Backend Look like
![Alt Text](path_or_url_to_image)




