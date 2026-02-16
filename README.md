<div align="center">

<img src="https://img.icons8.com/fluency/96/instagram-new.png" width="80" alt="InstaSketch logo" />

# InstaSketch

**Turn any image into an Instagram doodle — automatically**

[![Python](https://img.shields.io/badge/Python-3.7+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-Edge_Detection-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D4?style=for-the-badge&logo=windows&logoColor=white)](https://www.microsoft.com/windows)

<br>

<samp>A Python script that converts any image into edge-traced contours<br>and draws them automatically in Instagram's doodle canvas using mouse automation.</samp>

<br>

---

</div>

<br>

## ⚙️ How It Works

```
  Image  ➜  Grayscale  ➜  Blur  ➜  Edge Detection  ➜  Contour Tracing  ➜  Mouse Drawing
```

<table>
<tr>
<td width="50">1.</td>
<td><b>Edge Detection</b> — Uses Canny edge detection on a blurred grayscale image</td>
</tr>
<tr>
<td>2.</td>
<td><b>Contour Tracing</b> — Groups edge pixels into connected strokes (not individual dots)</td>
</tr>
<tr>
<td>3.</td>
<td><b>Continuous Drawing</b> — Holds mouse down and drags through each stroke for speed & clarity</td>
</tr>
<tr>
<td>4.</td>
<td><b>Preview</b> — Shows what will be drawn before starting so you can tweak settings</td>
</tr>
</table>

<br>

## 📦 Installation

```bash
pip install opencv-python pyautogui numpy
```

<br>

## 🚀 Usage

**1.** Place your image in the same folder and rename it to `input.jpg` (or change `IMAGE_PATH` in the script)

**2.** Run the script:
```bash
python doodle.py
```

**3.** A **preview window** will pop up — press any key to continue or <kbd>ESC</kbd> to cancel

**4.** You get a **10-second countdown** — switch to Instagram, open the doodle tool, and place your cursor at the **top-left** corner where the drawing should start

**5.** Sit back and watch it draw!

> [!TIP]
> **Abort anytime** by moving your mouse to the top-left corner of your screen (pyautogui failsafe)

<br>

## 🎛️ Configuration

All settings are at the top of `doodle.py`:

| Setting | Default | Description |
|:---|:---:|:---|
| `IMAGE_PATH` | `"input.jpg"` | Path to your input image |
| `SCALE` | `0.5` | Resize factor — smaller = faster, larger = more detail |
| `CANNY_LOW` | `30` | Lower edge threshold — lower picks up more edges |
| `CANNY_HIGH` | `100` | Upper edge threshold |
| `BLUR_KERNEL` | `3` | Gaussian blur size — reduces noise before edge detection |
| `DRAW_INTERVAL` | `0.003` | Delay between draw steps (seconds) — lower = faster |
| `MIN_CONTOUR_LENGTH` | `5` | Minimum points in a contour — filters out noise |
| `SIMPLIFY_EPSILON` | `0.5` | Contour simplification — lower = more detail |
| `PREVIEW` | `True` | Show preview window before drawing |
| `COUNTDOWN` | `10` | Seconds before drawing starts |

<br>

### 💡 Tips for Best Results

| Goal | What to Change |
|:---|:---|
| **More detail** | Lower `SIMPLIFY_EPSILON` to `0.2`, increase `SCALE` to `0.7` |
| **Faster drawing** | Raise `SIMPLIFY_EPSILON` to `1.5`, lower `SCALE` to `0.3` |
| **Cleaner edges** | Increase `BLUR_KERNEL` to `5` |
| **Best input** | High contrast images (logos, line art, text) work best |

<br>

## 📋 Requirements

| Dependency | Version |
|:---|:---|
| Python | 3.7+ |
| Platform | Windows |
| Libraries | `opencv-python` `pyautogui` `numpy` |

<br>

## ⚠️ Disclaimer

> [!NOTE]
> This project is for **educational purposes** only. Use responsibly and in accordance with Instagram's terms of service.

<br>

---

<div align="center">

<br>

**If you found this useful, drop a ⭐!**

<br>

Made with ❤️ and Python

</div>
