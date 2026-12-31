
import cv2
import time

# Read the input video
video = cv2.VideoCapture("video.mp4")

# Check whether video is opened
if not video.isOpened():
    print("Video not found!")
else:
    fps = video.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 30

    # Display normal speed
    print("Playing Normal Speed")

    while True:
        ret, frame = video.read()

        if not ret:
            break

        cv2.imshow("Normal Speed", frame)

        if cv2.waitKey(max(1, int(1000 / fps))) & 0xFF == ord('q'):
            break

    # Restart video
    video.set(cv2.CAP_PROP_POS_FRAMES, 0)

    # Display slow motion
    print("Playing Slow Motion")

    while True:
        ret, frame = video.read()

        if not ret:
            break

        cv2.imshow("Slow Motion", frame)

        if cv2.waitKey(max(1, int(2000 / fps))) & 0xFF == ord('q'):
            break

    # Restart video
    video.set(cv2.CAP_PROP_POS_FRAMES, 0)

    # Display fast motion
    print("Playing Fast Motion")

    while True:
        ret, frame = video.read()

        if not ret:
            break

        cv2.imshow("Fast Motion", frame)

        if cv2.waitKey(max(1, int(500 / fps))) & 0xFF == ord('q'):
            break

    # Release video
    video.release()

    # Close all windows
    cv2.destroyAllWindows()
