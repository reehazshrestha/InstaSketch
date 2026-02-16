import cv2
import pyautogui
import time

IMAGE_PATH = "input.jpg"
SCALE = 0.5
CANNY_LOW = 30
CANNY_HIGH = 100
BLUR_KERNEL = 3
DRAW_INTERVAL = 0.003
MIN_CONTOUR_LENGTH = 5
SIMPLIFY_EPSILON = 0.5
PREVIEW = True
COUNTDOWN = 10

pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

image = cv2.imread(IMAGE_PATH, cv2.IMREAD_GRAYSCALE)
if image is None:
    print("Image not found. Check file name.")
    exit()

image = cv2.resize(image, None, fx=SCALE, fy=SCALE)

blurred = cv2.GaussianBlur(image, (BLUR_KERNEL, BLUR_KERNEL), 0)

edges = cv2.Canny(blurred, CANNY_LOW, CANNY_HIGH)

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
edges = cv2.dilate(edges, kernel, iterations=1)

contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

filtered = []
for cnt in contours:
    if len(cnt) < MIN_CONTOUR_LENGTH:
        continue
    approx = cv2.approxPolyDP(cnt, SIMPLIFY_EPSILON, closed=False)
    if len(approx) >= 2:
        filtered.append(approx)

total_points = sum(len(c) for c in filtered)
print(f"Found {len(filtered)} strokes with {total_points} total points")

if PREVIEW:
    import numpy as np
    preview = np.zeros_like(edges)
    for cnt in filtered:
        pts = cnt.reshape(-1, 1, 2)
        cv2.polylines(preview, [pts], isClosed=False, color=255, thickness=1)
    cv2.imshow("Preview - Press any key to continue, ESC to cancel", preview)
    key = cv2.waitKey(0)
    cv2.destroyAllWindows()
    if key == 27:
        print("Cancelled.")
        exit()

print(f"You have {COUNTDOWN} seconds to open Instagram Doodle and place cursor at top-left...")

for i in range(COUNTDOWN, 0, -1):
    print(f"  {i}...")
    time.sleep(1)

start_x, start_y = pyautogui.position()
print("Drawing started! Move mouse to top-left corner to abort.")

for i, contour in enumerate(filtered):
    points = contour.reshape(-1, 2)

    fx, fy = int(points[0][0]), int(points[0][1])
    pyautogui.moveTo(start_x + fx, start_y + fy)
    pyautogui.mouseDown()

    for pt in points[1:]:
        px, py = int(pt[0]), int(pt[1])
        pyautogui.moveTo(start_x + px, start_y + py)
        time.sleep(DRAW_INTERVAL)

    pyautogui.mouseUp()

print("Done drawing!")
