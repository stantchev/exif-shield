# EXIF Shield

<p align="center">
  <img src="exif-shield-logo.jpg" alt="EXIF Shield Logo - Image Metadata Sanitization & Privacy Protection" width="220">
</p>

<p align="center">
  <strong>Image Metadata Sanitization & Privacy Protection</strong>
</p>

<p align="center">
  A lightweight Python security utility designed to remove potentially sensitive metadata from digital images before they are shared online.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="MIT License">
  <img src="https://img.shields.io/badge/Focus-Privacy%20%26%20Security-blue?style=flat-square" alt="Privacy and Security">
  <img src="https://img.shields.io/badge/Platform-Cross--Platform-lightgrey?style=flat-square" alt="Cross Platform">
</p>

---

## Overview

Digital images often contain more information than what is visible to the human eye.

Modern cameras and smartphones automatically embed metadata into photographs, potentially exposing sensitive information such as GPS coordinates, capture timestamps, device identification, camera specifications, and software details.

When images are uploaded to websites, social media platforms, forums, or shared directly with other people, this information may unintentionally disclose details about the photographer, their device, or their location.

**EXIF Shield** is a lightweight Python-based privacy and security utility that processes images, removes their original embedded metadata through image reconstruction, and generates a new, controlled EXIF metadata structure.

Its primary purpose is to reduce unnecessary metadata exposure and help users maintain better control over the information embedded in their photographs.

## Demonstration

Below is a demonstration showing how EXIF Shield strips sensitive embedded metadata (such as exact GPS coordinates, exact capture time, and camera/device specifics) and replaces it with a generic, controlled profile:

<p align="center">
  <img src="exif-shield-demo-image.jpg" alt="EXIF Shield Before and After Demonstration" width="100%">
</p>

## Key Features

| Feature                    | Description                                                                              |
| -------------------------- | ---------------------------------------------------------------------------------------- |
| Metadata Sanitization      | Reconstructs images without retaining their original embedded metadata.                  |
| GPS Exclusion              | Does not write GPS coordinates into the generated EXIF metadata.                         |
| Controlled EXIF Generation | Generates a predefined EXIF structure instead of retaining the original camera metadata. |
| Batch Processing           | Automatically processes supported images in the script directory.                        |
| Sequential Renaming        | Renames processed images using a standardized `IMG_001.jpg` naming convention.           |
| JPEG Normalization         | Converts supported image formats into JPEG output.                                       |
| Original File Cleanup      | Removes original files after successful processing and output generation.                |

## Supported Formats

**Input formats:**

- JPEG / JPG
- PNG
- TIFF / TIF
- WebP

**Output format:**

- JPEG (`.jpg`)

All successfully processed images are exported as JPEG files.

## Installation

### Requirements

- Python 3.10 or newer
- Pillow
- piexif

### 1. Clone the repository

```bash
git clone https://github.com/stantchev/exif-shield.git
```

### 2. Navigate to the project directory

```bash
cd exif-shield
```

### 3. Install dependencies

```bash
pip install Pillow piexif
```

### 4. Run the script

```bash
python exif-shield
```

## Usage

EXIF Shield is designed to work directly from the directory containing the images.

### 1. Prepare your images

Place the images you want to process in the same directory as `main.py`.

### 2. Execute the script

```bash
python main.py
```

### 3. Automatic processing

The utility will:

1. Scan the script directory for supported image formats.
2. Open each detected image.
3. Reconstruct the image without its original metadata.
4. Generate the predefined EXIF metadata structure.
5. Export the processed image as a JPEG file.
6. Assign a sequential filename.
7. Remove the original file after successful processing.

### Example

**Before:**

```text
photo_2026.jpg
vacation.png
screenshot.webp
```

**After:**

```text
IMG_001.jpg
IMG_002.jpg
IMG_003.jpg
```

The output files contain the newly generated EXIF metadata rather than the original metadata.

## Metadata Handling

EXIF Shield uses the `piexif` library to construct a controlled EXIF metadata structure.

The current implementation uses a predefined camera metadata profile.

| Metadata field              | Handling             |
| --------------------------- | -------------------- |
| Original GPS Coordinates    | Removed              |
| Original Device Information | Removed              |
| Original Capture Timestamp  | Replaced             |
| Original Camera Settings    | Replaced             |
| Camera Manufacturer         | Generated EXIF value |
| Camera Model                | Generated EXIF value |
| Lens Information            | Generated EXIF value |
| Exposure Information        | Generated EXIF value |

The generated metadata profile currently uses an iPhone 15 Pro configuration.

**Important:** Generated camera information is a manually defined metadata profile. It does not establish or authenticate the actual device used to capture an image.

## Security & Privacy Considerations

Image metadata can be a valuable source of information during OSINT investigations and digital forensic analysis.

Depending on the device and application used, metadata may reveal:

- Geographic coordinates associated with an image.
- Approximate or exact capture dates and times.
- Camera and smartphone identification.
- Lens and exposure characteristics.
- Image processing software.
- Other embedded technical information.

EXIF Shield helps reduce this exposure by reconstructing images and generating a controlled metadata structure.

### Important Limitations

EXIF Shield is designed as a lightweight image metadata utility, not a complete digital privacy solution.

Users should be aware that:

- The current implementation does not guarantee removal of every possible metadata format or ancillary data block.
- The generated EXIF information is not proof of image authenticity or device origin.
- Image content itself may still reveal identifying information, including faces, landmarks, documents, reflections, and recognizable locations.
- JPEG recompression may result in some image quality loss.
- Original files are deleted after successful processing. Maintain independent backups before execution.

For sensitive material, independently inspect the resulting files before publication.

## Project Structure

```text
exif-shield/
│
├── exif-shield.py
├── README.md
└── LICENSE
```

## Dependencies

EXIF Shield relies on two lightweight Python libraries:

- [Pillow](https://python-pillow.org/) – Image loading, reconstruction, conversion, and processing.
- [piexif](https://github.com/hMatoba/Piexif) – EXIF metadata generation and manipulation.

## Intended Use

EXIF Shield is intended for legitimate privacy protection and personal information security.

Potential use cases include:

- Sanitizing photographs before publishing them online.
- Reducing accidental location disclosure.
- Preparing images for public forums and communities.
- Improving personal digital privacy practices.
- Learning about image metadata and privacy risks.

## License

This project is distributed under the MIT License.

See [LICENSE](LICENSE) for more information.

## Disclaimer

EXIF Shield is provided for educational and legitimate privacy-protection purposes.

The software is provided "AS IS", without warranty of any kind. The author is not responsible for data loss, unintended disclosure, or damages resulting from its use.

Always maintain backups of original files and verify processed images before sharing them.

---

<p align="center">
  <strong>EXIF Shield</strong>
  <br>
  Privacy starts with what you share.
</p>
