import cv2
from fer import FER

# Step 3.1: Open camera
camera = cv2.VideoCapture(0)

# Step 3.2: Initialize FER detector
detector = FER(mtcnn=True)  # mtcnn=True improves face detection accuracy

while True:
    ret, frame = camera.read()
    if not ret:
        break

    # Step 3.3: Detect emotions in the frame
    faces = detector.detect_emotions(frame)

    # Step 3.4: For each face, get dominant emotion
    for face in faces:
        (x, y, w, h) = face["box"]
        emotions = face["emotions"]
        dominant_emotion, score = max(emotions.items(), key=lambda item: item[1])

        # Step 3.5: Draw rectangle and label
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, f"{dominant_emotion} ({score:.2f})", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

    cv2.imshow("Mini EMO Robot", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()