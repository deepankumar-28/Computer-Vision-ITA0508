
import cv2

# Read the input image
img = cv2.imread("sample.jpg")

# Check whether image is loaded
if img is None:
    print("Image not found!")
else:
    # Rotate image 90 degrees clockwise
    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # Display original image
    cv2.imshow("Original Image", img)

    # Display rotated image
    cv2.imshow("90 Degree Clockwise Rotated Image", rotated)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()
