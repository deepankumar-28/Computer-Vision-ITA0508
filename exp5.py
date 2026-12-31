
import cv2
import matplotlib.pyplot as plt

# Read the input image
img = cv2.imread("sample.jpg")

# Check whether image is loaded
if img is None:
    print("Image not found!")
else:
    # Convert BGR image into RGB
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Separate colour channels
    colors = ('b', 'g', 'r')

    # Calculate and display histogram
    for i, color in enumerate(colors):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(hist, color=color)

    # Set histogram details
    plt.title("Colour Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 256])

    # Display original image
    cv2.imshow("Original Image", img)

    # Display histogram
    plt.show()

    # Close image window
    cv2.destroyAllWindows()
