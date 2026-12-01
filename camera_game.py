
import cv2
import mediapipe as mp
import time
from pathlib import Path

from gesture_detector import classify_gesture
from ai.random_agent import RandomAgent
from game_logic import determine_winner


def main():
    model_path = Path(__file__).parent / "hand_landmarker.task"

    if not model_path.exists():
        print("Error: Hand model not found!")
        return

    # MediaPipe initialization
    options = mp.tasks.vision.HandLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(
            model_asset_path=str(model_path)
        ),
        running_mode=mp.tasks.vision.RunningMode.VIDEO,
        num_hands=1,
        min_hand_detection_confidence=0.7,
        min_tracking_confidence=0.7
    )

    ai = RandomAgent()

    human_score = 0
    ai_score = 0
    draws = 0

    human_move = "Waiting..."
    ai_move = "Waiting..."
    round_result = "Show your hand and press SPACE!"

    with mp.tasks.vision.HandLandmarker.create_from_options(
        options
    ) as detector:

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():
            print("Could not open webcam.")
            return

        connections = (
            mp.tasks.vision.HandLandmarksConnections.HAND_CONNECTIONS
        )

        while True:
            success, frame = camera.read()

            if not success:
                break

            frame = cv2.flip(frame, 1)

            rgb_frame = cv2.cvtColor(
                frame, cv2.COLOR_BGR2RGB
            )

            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb_frame
            )

            timestamp_ms = int(time.monotonic() * 1000)

            result = detector.detect_for_video(
                mp_image,
                timestamp_ms
            )

            current_gesture = "unknown"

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

                    # Draw landmarks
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

                    current_gesture = classify_gesture(hand)

            # Display detected gesture
            cv2.putText(
                frame,
                f"Your Move: {current_gesture.upper()}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

            # Display scores
            cv2.putText(
                frame,
                f"YOU: {human_score}",
                (20, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"AI: {ai_score}",
                (20, 140),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                f"DRAWS: {draws}",
                (20, 180),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            # Display previous round
            cv2.putText(
                frame,
                f"AI Move: {ai_move.upper()}",
                (20, 240),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Result: {round_result.upper()}",
                (20, 285),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            cv2.putText(
                frame,
                "SPACE = PLAY | R = RESET | Q = QUIT",
                (20, frame.shape[0] - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )

            cv2.imshow("Rock Paper Scissors - Human vs AI", frame)

            key = cv2.waitKey(1) & 0xFF

            # Play one round
            if key == ord(" ") and current_gesture != "unknown":

                human_move = current_gesture
                ai_move = ai.choose_move()

                winner = determine_winner(
                    human_move,
                    ai_move
                )

                if winner == "human":
                    human_score += 1
                    round_result = "YOU WIN!"

                elif winner == "ai":
                    ai_score += 1
                    round_result = "AI WINS!"

                else:
                    draws += 1
                    round_result = "DRAW!"

            # Reset scores
            elif key == ord("r"):
                human_score = 0
                ai_score = 0
                draws = 0

                human_move = "Waiting..."
                ai_move = "Waiting..."
                round_result = "New game!"

            # Quit
            elif key == ord("q"):
                break

        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
