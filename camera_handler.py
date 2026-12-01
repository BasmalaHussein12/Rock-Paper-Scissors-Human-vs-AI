
import cv2
import mediapipe as mp
import time
from pathlib import Path

from gesture_detector import classify_gesture


def main():
    # Locate the hand detection model
    model_path = Path(__file__).parent / "hand_landmarker.task"

    if not model_path.exists():
        print("Error: hand_landmarker.task not found!")
        return

    # Initialize MediaPipe Tasks
    BaseOptions = mp.tasks.BaseOptions
    HandLandmarker = mp.tasks.vision.HandLandmarker
    HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
    RunningMode = mp.tasks.vision.RunningMode

    options = HandLandmarkerOptions(
        base_options=BaseOptions(
            model_asset_path=str(model_path)
        ),
        running_mode=RunningMode.VIDEO,
        num_hands=1,
        min_hand_detection_confidence=0.7,
        min_tracking_confidence=0.7
    )

    # Create hand detector
    with HandLandmarker.create_from_options(options) as detector:

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():
            print("Error: Could not open webcam.")
            return

        print("Camera started! Press Q to quit.")

        connections = (
            mp.tasks.vision.HandLandmarksConnections.HAND_CONNECTIONS
        )

        while True:
            success, frame = camera.read()

            if not success:
                print("Could not read camera frame.")
                break

            frame = cv2.flip(frame, 1)

            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(
                frame, cv2.COLOR_BGR2RGB
            )

            # Create MediaPipe image
            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb_frame
            )

            # Detect hand
            timestamp_ms = int(time.monotonic() * 1000)

            result = detector.detect_for_video(
                mp_image,
                timestamp_ms
            )

            if result.hand_landmarks:

                for hand in result.hand_landmarks:

                    height, width, _ = frame.shape

                    # Draw hand connections
                    for connection in connections:
                        start = connection.start
                        end = connection.end

                        x1 = int(hand[start].x * width)
                        y1 = int(hand[start].y * height)

                        x2 = int(hand[end].x * width)
                        y2 = int(hand[end].y * height)

                        cv2.line(
                            frame,
                            (x1, y1),
                            (x2, y2),
                            (0, 255, 0),
                            2
                        )

                    # Draw hand landmarks
                    for landmark in hand:
                        x = int(landmark.x * width)
                        y = int(landmark.y * height)

                        cv2.circle(
                            frame,
                            (x, y),
                            5,
                            (255, 0, 255),
                            -1
                        )

                    # Recognize hand gesture
                    gesture = classify_gesture(hand)

                    cv2.putText(
                        frame,
                        f"Gesture: {gesture.upper()}",
                        (20, 85),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255, 255, 0),
                        2
                    )

                cv2.putText(
                    frame,
                    "HAND DETECTED!",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

            else:
                cv2.putText(
                    frame,
                    "Show your hand",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2
                )

            cv2.imshow(
                "Rock Paper Scissors - Hand Tracking",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
