
import cv2

# Read the input image
img = cv2.imread("sample.jpg")

# Check whether image is loaded
if img is None:
    print("Image not found!")
else:
    # Convert image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply histogram equalization
    equalized = cv2.equalizeHist(gray)

    # Display original image
    cv2.imshow("Original Image", img)

    # Display grayscale image
    cv2.imshow("Grayscale Image", gray)

    # Display equalized image
    cv2.imshow("Histogram Equalized Image", equalized)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()
