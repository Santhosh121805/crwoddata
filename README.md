# CrowdHuman Calibration Images

This repository contains a subset of 60 calibration images extracted from the **CrowdHuman** dataset (validation split), along with the script used to stream/download them.

## Contents
* `calibration_images/`: Directory containing 60 high-quality crowd images (`calib_img_00.jpg` to `calib_img_59.jpg`).
* `get_images.py`: A lightweight Python script to stream the images directly from Hugging Face using the `datasets` library.

## How to Download Again
If you need to recreate the folder, you can run the script:
1. Install requirements:
   ```bash
   pip install datasets pillow
   ```
2. Run the script:
   ```bash
   python get_images.py
   ```
