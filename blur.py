import os
import cv2
import mediapipe as mp
import winsound



BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUSIC_PATH = os.path.join(BASE_DIR, "fotokitablur.wav")

CAMERA_INDEX = 0
WINDOW_NAME = "Peace Blur"
BLUR_KERNEL = (61, 61)

MAX_NUM_HANDS = 1
MIN_DETECTION_CONFIDENCE = 0.5
MIN_TRACKING_CONFIDENCE = 0.5

ESC_KEY = 27



INDEX_FINGER_TIP = 8
INDEX_FINGER_PIP = 6

MIDDLE_FINGER_TIP = 12
MIDDLE_FINGER_PIP = 10

RING_FINGER_TIP = 16
RING_FINGER_PIP = 14

PINKY_FINGER_TIP = 20
PINKY_FINGER_PIP = 18


mp_hands = mp.solutions.hands

hand_detector = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=MAX_NUM_HANDS,
    min_detection_confidence=MIN_DETECTION_CONFIDENCE,
    min_tracking_confidence=MIN_TRACKING_CONFIDENCE,
)



def validate_music_file():
    """Memastikan file musik tersedia."""
    if not os.path.isfile(MUSIC_PATH):
        raise FileNotFoundError(
            "File musik tidak ditemukan.\n"
            f"Pastikan file berada di:\n{MUSIC_PATH}"
        )


def play_music():
    """Memutar musik secara otomatis dan berulang."""
    winsound.PlaySound(
        MUSIC_PATH,
        winsound.SND_FILENAME
        | winsound.SND_ASYNC
        | winsound.SND_LOOP,
    )


def stop_music():
    """Menghentikan musik yang sedang diputar."""
    winsound.PlaySound(None, winsound.SND_PURGE)



def is_finger_up(landmarks, tip_id, pip_id):
    """Memeriksa apakah jari sedang terangkat."""
    return landmarks[tip_id].y < landmarks[pip_id].y


def is_peace_gesture(landmarks):
    """Memeriksa apakah tangan membentuk gesture peace."""
    index_up = is_finger_up(
        landmarks,
        INDEX_FINGER_TIP,
        INDEX_FINGER_PIP,
    )

    middle_up = is_finger_up(
        landmarks,
        MIDDLE_FINGER_TIP,
        MIDDLE_FINGER_PIP,
    )

    ring_up = is_finger_up(
        landmarks,
        RING_FINGER_TIP,
        RING_FINGER_PIP,
    )

    pinky_up = is_finger_up(
        landmarks,
        PINKY_FINGER_TIP,
        PINKY_FINGER_PIP,
    )

    return index_up and middle_up and not ring_up and not pinky_up


def detect_peace_gesture(frame):
    """Mendeteksi gesture peace dari frame kamera."""
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    rgb_frame.flags.writeable = False
    detection_result = hand_detector.process(rgb_frame)
    rgb_frame.flags.writeable = True

    if not detection_result.multi_hand_landmarks:
        return False

    for hand_landmarks in detection_result.multi_hand_landmarks:
        if is_peace_gesture(hand_landmarks.landmark):
            return True

    return False



def apply_blur(frame):
    """Memberikan Gaussian Blur pada seluruh frame."""
    return cv2.GaussianBlur(
        frame,
        BLUR_KERNEL,
        sigmaX=0,
    )



def run_camera():
    """Menjalankan kamera dan proses deteksi gesture."""
    camera = cv2.VideoCapture(CAMERA_INDEX)

    if not camera.isOpened():
        raise RuntimeError(
            "Kamera tidak dapat dibuka. "
            "Pastikan kamera tersedia dan tidak digunakan aplikasi lain."
        )

    try:
        play_music()

        while True:
            success, frame = camera.read()

            if not success:
                print("Gagal membaca frame dari kamera.")
                break

            frame = cv2.flip(frame, 1)

            peace_detected = detect_peace_gesture(frame)

            if peace_detected:
                frame = apply_blur(frame)

            cv2.imshow(WINDOW_NAME, frame)

            pressed_key = cv2.waitKey(1) & 0xFF

            if pressed_key == ESC_KEY:
                break

    finally:
        stop_music()
        camera.release()
        cv2.destroyAllWindows()




def main():
    """Menjalankan aplikasi."""
    validate_music_file()

    try:
        run_camera()
    finally:
        hand_detector.close()


if __name__ == "__main__":
    main()