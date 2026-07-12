import os
from datasets import load_dataset

# 1. Create your calibration folder
folder_name = "calibration_images"
os.makedirs(folder_name, exist_ok=True)

print("Connecting to the dataset stream...")
# 2. 'streaming=True' is the magic part. It doesn't download the big zip files.
dataset = load_dataset("sshao0516/CrowdHuman", split="validation", streaming=True)

print("Pulling exactly 60 images...")
count = 0
for item in dataset:
    image = item["image"]
    
    # 3. Save the image directly to your folder
    image_path = os.path.join(folder_name, f"calib_img_{count:02d}.jpg")
    image.save(image_path)
    count += 1
    
    # 4. Stop exactly at 60
    if count >= 60:
        break

print(f"Done! 60 images are now saved in '{folder_name}'.")
