import cv2
import numpy as np
import mediapipe as mp
import pyautogui
import time

# Initialize MediaPipe
mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

# Get screen size
screen_width, screen_height = pyautogui.size()

# Smooth movement setup
prev_x, prev_y = 0, 0
smoothening = 6

# Virtual control frame size
frame_margin = 50  # Lower margin = wider control area

# Detect which fingers are up
def fingers_up(hand_landmarks):
    tips = [4, 8, 12, 16, 20]
    fingers = []

    # Thumb
    if hand_landmarks.landmark[tips[0]].x < hand_landmarks.landmark[tips[0] - 1].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for tip in tips[1:]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers

# Detect gestures
def detect_gesture(fingers):
    if fingers == [1, 0, 0, 0, 0]:
        return "LEFT_CLICK"
    elif fingers == [0, 1, 1, 0, 0]:
        return "RIGHT_CLICK"
    elif fingers == [1, 1, 1, 1, 1]:
        return "SCREENSHOT"
    return None

# Setup webcam
cap = cv2.VideoCapture(0)
last_action_time = 0
action_delay = 1  # seconds
prev_action = None

with mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.8, min_tracking_confidence=0.8) as hands:
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            continue

        # Flip and process
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        frame_height, frame_width, _ = frame.shape

        # Draw the control area on webcam feed
        cv2.rectangle(frame, (frame_margin, frame_margin), (frame_width - frame_margin, frame_height - frame_margin), (255, 0, 255), 2)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                fingers = fingers_up(hand_landmarks)
                gesture = detect_gesture(fingers)

                # Cursor movement (index finger only)
                if fingers[1] == 1 and fingers.count(1) == 1:
                    x = int(hand_landmarks.landmark[8].x * frame_width)
                    y = int(hand_landmarks.landmark[8].y * frame_height)

                    # Clip to control area
                    x = np.clip(x, frame_margin, frame_width - frame_margin)
                    y = np.clip(y, frame_margin, frame_height - frame_margin)

                    # Convert to screen coordinates
                    screen_x = np.interp(x, [frame_margin, frame_width - frame_margin], [0, screen_width])
                    screen_y = np.interp(y, [frame_margin, frame_height - frame_margin], [0, screen_height])

                    # Smooth motion
                    curr_x = prev_x + (screen_x - prev_x) / smoothening
                    curr_y = prev_y + (screen_y - prev_y) / smoothening
                    pyautogui.moveTo(curr_x, curr_y)
                    prev_x, prev_y = curr_x, curr_y

                # Gesture actions
                current_time = time.time()
                if gesture and (gesture != prev_action or current_time - last_action_time > action_delay):
                    if gesture == "LEFT_CLICK":
                        pyautogui.click()
                        print("🖱 LEFT CLICK")
                    elif gesture == "RIGHT_CLICK":
                        pyautogui.rightClick()
                        print("🖱 RIGHT CLICK")
                    elif gesture == "SCREENSHOT":
                        filename = f"screenshot_{int(time.time())}.png"
                        pyautogui.screenshot(filename)
                        print(f"📸 SCREENSHOT SAVED: {filename}")
                    prev_action = gesture
                    last_action_time = current_time

        cv2.imshow("Virtual Mouse - Eswari ❤", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()