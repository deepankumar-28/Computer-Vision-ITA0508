
import cv2
import numpy as np

# Read the input image
img = cv2.imread("sample.jpg")

# Check whether image is loaded
if img is None:
    print("Image not found!")
else:
    # Convert image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Create a kernel
    kernel = np.ones((5, 5), np.uint8)

    # Apply erosion
    erosion = cv2.erode(gray, kernel, iterations=1)

    # Display original image
    cv2.imshow("Original Image", img)

    # Display grayscale image
    cv2.imshow("Grayscale Image", gray)

    # Display eroded image
    cv2.imshow("Eroded Image", erosion)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()
