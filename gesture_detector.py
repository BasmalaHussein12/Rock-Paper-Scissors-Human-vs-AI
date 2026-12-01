
"""
Hand Gesture Recognition.

Recognizes:
- Rock
- Paper
- Scissors

Uses MediaPipe's 21 hand landmarks.
"""


def is_finger_extended(landmarks, tip_id, pip_id):
    """
    Checks whether a finger is extended.

    In image coordinates, smaller y means higher position.
    """
    tip = landmarks[tip_id]
    pip = landmarks[pip_id]

    return tip.y < pip.y


def classify_gesture(landmarks):
    """
    Classifies a hand gesture using four fingers.

    Returns:
        rock, paper, scissors, or unknown
    """

    index = is_finger_extended(landmarks, 8, 6)
    middle = is_finger_extended(landmarks, 12, 10)
    ring = is_finger_extended(landmarks, 16, 14)
    pinky = is_finger_extended(landmarks, 20, 18)

    fingers = [index, middle, ring, pinky]

    # All four fingers are folded
    if not any(fingers):
        return "rock"

    # All four fingers are extended
    if all(fingers):
        return "paper"

    # Only index and middle fingers are extended
    if index and middle and not ring and not pinky:
        return "scissors"

    return "unknown"
