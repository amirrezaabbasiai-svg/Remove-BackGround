# ✂️ Local Background Removal with OpenCV & GrabCut

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8+" />
  <img src="https://img.shields.io/badge/OpenCV-4.x-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/Algorithm-GrabCut_Segmentation-orange?style=for-the-badge" alt="GrabCut" />
  <img src="https://img.shields.io/badge/Execution-100%25_Offline_%2F_Local-green?style=for-the-badge" alt="Offline / Local" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License" />
</p>

---

## 📖 Overview

**Remove-BackGround** is a lightweight, 100% offline image processing tool that isolates foreground subjects and strips unwanted backgrounds using **OpenCV** and the **GrabCut algorithm** (Gaussian Mixture Models & Graph-Cut Energy Minimization).

It provides two flexible operational modes:
1. **Automatic Mode (`removebgauto.py`)**: Automatically detects the main subject silhouette using thresholding and contour bounding boxes.
2. **Manual ROI Mode (`removebgmanual.py`)**: Allows custom region-of-interest coordinate definitions for fine-grained control over complex scenes.

---

## ✨ Key Features

- 🪄 **Dual Operational Modes**:
  - **Auto Mode**: Computes the optimal bounding box automatically from the largest image contour.
  - **Manual Mode**: Allows custom $(x, y, w, h)$ bounding coordinates to target specific subjects in cluttered photos.

- 🔒 **100% Offline & Private**:
  - Runs completely locally without cloud API calls, third-party subscriptions, or privacy concerns.

- ⚡ **Lightweight & Fast**:
  - Powered strictly by OpenCV and NumPy—no multi-gigabyte deep learning model weights required.

- 🎯 **High-Quality Segmentation**:
  - Utilizes iterative GrabCut graph-cut optimization (5 iterations) with Gaussian Mixture Models (GMM) for clean foreground-background separation.

---

## 🏗️ Architecture & Pipeline

```
 ┌────────────────────────────────────────────────────────┐
 │            Input Image (e.g. e.jpg)                    │
 └───────────────────────────┬────────────────────────────┘
                             │
            ┌────────────────┴────────────────┐
            ▼                                 ▼
   [Auto Mode: removebgauto.py]      [Manual Mode: removebgmanual.py]
   • Grayscale conversion             • Custom ROI Coordinates
   • Inverse binary thresholding        rect = (x, y, w, h)
   • Find largest contour & bbox      
            │                                 │
            └────────────────┬────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │        GrabCut Energy Minimization (5 iterations)      │
 │  - Background GMM & Foreground GMM (1x65 models)       │
 │  - Mask generation (Definite/Probable BG vs FG)        │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │        Binary Mask Filtering & Alpha Compositing       │
 └───────────────────────────┬────────────────────────────┘
                             │
                             ▼
 ┌────────────────────────────────────────────────────────┐
 │     Saved Output (output.jpg) + Interactive Preview    │
 └────────────────────────────────────────────────────────┘
```

---

## 📁 Repository Structure

```plaintext
Remove-BackGround/
├── removebgauto.py     # Automatic foreground detection & background removal script
├── removebgmanual.py   # Manual bounding box background removal script
├── requirements.txt    # Python dependencies (OpenCV, NumPy, Matplotlib)
├── e.jpg               # Sample input image
├── output.jpg          # Resulting isolated foreground image
└── README.md           # Project documentation
```

---

## ⚙️ Prerequisites & Setup

### 1. Requirements
- **Python 3.8+**
- Image files (`.jpg`, `.png`, `.jpeg`, `.webp`, `.bmp`)

---

### 2. Installation Steps

#### Step 1: Clone the Repository
```bash
git clone https://github.com/amirrezaabbasiai-svg/Remove-BackGround.git
cd Remove-BackGround
```

#### Step 2: Create a Virtual Environment
**On Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

*(Or install manually: `pip install opencv-python numpy matplotlib`)*

---

## 🚀 How to Run

### Option 1: Automatic Background Removal
1. Place your target image in the root directory named **`e.jpg`** (or update the filename in `removebgauto.py`).
2. Run the script:
   ```bash
   python removebgauto.py
   ```
3. The script will automatically locate the subject, strip the background, display the preview, and save the result as **`output.jpg`**.

---

### Option 2: Manual ROI Background Removal
For fine-tuned control over which subject to extract in a cluttered image:

1. Open `removebgmanual.py` and adjust the rectangle coordinates:
   ```python
   # rect = (x_start, y_start, width, height)
   rect = (221, 317, 427, 954)
   ```
2. Run the script:
   ```bash
   python removebgmanual.py
   ```
3. The extracted subject will be saved to **`output.jpg`**.

---

## 💡 How to Save with Transparent Background (PNG)

By default, the scripts multiply the mask with the 3-channel BGR image (rendering the background black). To export with a **transparent alpha channel**, use the following 4-channel BGRA conversion:

```python
# Convert BGR to BGRA and apply mask to alpha channel
b, g, r = cv2.split(img)
alpha = (mask2 * 255).astype('uint8')
rgba = cv2.merge([b, g, r, alpha])

cv2.imwrite("output_transparent.png", rgba)
```

---

## 🧩 Technical Deep Dive: The GrabCut Algorithm

The GrabCut algorithm partitions an image using energy minimization via graph cuts:
1. **GMM Initialization**: Initializes two Gaussian Mixture Models (one for background pixels outside the bounding box, one for pixels inside the box).
2. **Iterative Graph Cut**: Assigns each pixel to the foreground or background class to minimize an energy function balancing color continuity and boundary sharpness.
3. **Mask Decoding**:
   - `0`: Definite Background
   - `1`: Definite Foreground
   - `2`: Probable Background
   - `3`: Probable Foreground
   - The script isolates classes `1` and `3` as the final subject mask (`mask2 = np.where((mask == 2) | (mask == 0), 0, 1)`).

---

## ❓ Troubleshooting & FAQs

<details>
<summary><b>1. Error: <code>FileNotFoundError: e.jpg not found</code>?</b></summary>
Ensure an image named <code>e.jpg</code> exists in the root project folder, or change line 4 in the script to match your image path.
</details>

<details>
<summary><b>2. Running on a headless server without a display?</b></summary>
Comment out or remove the GUI display calls at the end of the script:
<pre><code># cv2.imshow("Result", result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()</code></pre>
The file will still be created and saved as <code>output.jpg</code>.
</details>

<details>
<summary><b>3. Subject edges appear rough or jagged?</b></summary>
You can increase the number of GrabCut iterations from 5 to 8 or apply Gaussian blur / Guided Filter to the mask before compositing:
<pre><code>cv2.grabCut(img, mask, rect, bgmodel, fgmodel, 8, cv2.GC_INIT_WITH_RECT)</code></pre>
</details>

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
