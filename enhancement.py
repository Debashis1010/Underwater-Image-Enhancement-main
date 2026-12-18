
import cv2
import numpy as np
from pathlib import Path


def enhance_underwater_image(image):
    # Step 1: Color correction
    image = image.astype(np.float32)

    mean_b = np.mean(image[:, :, 0])
    mean_g = np.mean(image[:, :, 1])
    mean_r = np.mean(image[:, :, 2])

    gray_mean = (mean_b + mean_g + mean_r) / 3

    image[:, :, 0] *= gray_mean / (mean_b + 1e-6)
    image[:, :, 1] *= gray_mean / (mean_g + 1e-6)
    image[:, :, 2] *= gray_mean / (mean_r + 1e-6)

    image = np.clip(image, 0, 255).astype(np.uint8)

    # Step 2: Improve contrast using CLAHE
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

    l, a, b = cv2.split(lab)

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    l = clahe.apply(l)

    enhanced_lab = cv2.merge((l, a, b))

    enhanced = cv2.cvtColor(
        enhanced_lab,
        cv2.COLOR_LAB2BGR
    )

    # Step 3: Improve image sharpness
    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])

    enhanced = cv2.filter2D(
        enhanced, -1, kernel
    )

    return enhanced


# Main program
input_folder = Path("dataset/original")
output_folder = Path("dataset/enhanced")

output_folder.mkdir(parents=True, exist_ok=True)

image_extensions = [".jpg", ".jpeg", ".png"]

images = [
    p for p in input_folder.iterdir()
    if p.suffix.lower() in image_extensions
]

if not images:
    print("No images found in dataset/original!")
else:
    for image_path in images:

        image = cv2.imread(str(image_path))

        if image is None:
            print(f"Could not read: {image_path.name}")
            continue

        result = enhance_underwater_image(image)

        output_path = output_folder / image_path.name

        cv2.imwrite(str(output_path), result)

        print(f"Enhanced successfully: {image_path.name}")

print("Processing completed!")
