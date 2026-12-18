# 🌊 Underwater Image Enhancement

Underwater images often look blue or green, low in contrast, and blurry
because water absorbs and scatters light. This project uses classical
image processing with OpenCV to restore natural colors and improve
clarity, with no training data or GPU required.

## ✨ How It Works
1. **Color correction (gray-world algorithm):** Balances the B, G and R
   channel means to remove the blue/green color cast.
2. **Contrast enhancement (CLAHE):** Converts the image to LAB color space
   and applies Contrast Limited Adaptive Histogram Equalization
   (clip limit 2.0, 8x8 tiles) to the lightness channel only, so colors
   stay natural.
3. **Sharpening:** Applies a 3x3 sharpening kernel to bring back edge
   detail lost to water scattering.

## 🛠️ Tech Stack
- Python 3
- OpenCV (`opencv-python`)
- NumPy

## 📁 Project Structure
├── enhancement.py        # Main enhancement script
├── dataset/
│   ├── original/         # Put input images here
│   └── enhanced/         # Enhanced output is saved here
├── image.jpg             # Sample image
├── requirements.txt
└── README.md

## 🚀 Getting Started
1. Clone the repository
   git clone https://github.com/<Debashis1010>/Underwater-Image-Enhancement.git
   cd Underwater-Image-Enhancement
2. Install dependencies
   pip install opencv-python numpy
3. Add your images (.jpg, .jpeg, .png) to `dataset/original/`
4. Run the script
   python enhancement.py
5. Find the results in `dataset/enhanced/`

## 📊 Results
| Original | Enhanced |
|----------|----------|
| ![before](dataset/original/sample.jpg) | ![after](dataset/enhanced/sample.jpg) |

## 🎯 Applications
- Marine biology and ocean research
- Underwater photography
- Underwater robotics and inspection
- Preprocessing step for object detection on underwater images

## 🔮 Future Improvements
- Add dehazing (e.g., Dark Channel Prior)
- Add quality metrics (PSNR, SSIM, UIQM, UCIQE)
- Add a command-line interface and video support
- Compare against deep learning models

## 📄 License
MIT License
