
import cv2

# Read the input image
img = cv2.imread("sample.jpg")

# Check whether image is loaded
if img is None:
    print("Image not found!")
else:
    # Get original image dimensions
    height, width = img.shape[:2]

    # Resize image to bigger size
    bigger = cv2.resize(img, (width * 2, height * 2),
                        interpolation=cv2.INTER_LINEAR)

    # Resize image to smaller size
    smaller = cv2.resize(img, (width // 2, height // 2),
                         interpolation=cv2.INTER_AREA)

    # Display original image
    cv2.imshow("Original Image", img)

    # Display bigger image
    cv2.imshow("Bigger Image", bigger)

    # Display smaller image
    cv2.imshow("Smaller Image", smaller)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()
