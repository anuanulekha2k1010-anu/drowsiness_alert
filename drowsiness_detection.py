import cv2
import dlib
import numpy as np
from playsound import playsound
import os

def start_detection():

    def eye_aspect_ratio(eye):
        A = np.linalg.norm(eye[1] - eye[5])
        B = np.linalg.norm(eye[2] - eye[4])
        C = np.linalg.norm(eye[0] - eye[3])
        return (A + B) / (2.0 * C)

    def sound_alarm():
        try:
            base_path = os.path.dirname(__file__)
            alarm_path = os.path.join(base_path, "alarm.mp3")
            playsound(alarm_path)
        except Exception as e:
            print("Alarm error:", e)

    # 🔥 FIXED camera issue
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Error: Camera not accessible")
        return

    detector = dlib.get_frontal_face_detector()
    predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

    EAR_THRESHOLD = 0.25
    COUNTER = 0
    ALARM_ON = False

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Failed to grab frame")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector(gray)

        for face in faces:
            shape = predictor(gray, face)
            shape_np = np.array([(shape.part(i).x, shape.part(i).y) for i in range(68)])

            left_eye = shape_np[42:48]
            right_eye = shape_np[36:42]

            leftEAR = eye_aspect_ratio(left_eye)
            rightEAR = eye_aspect_ratio(right_eye)

            ear = (leftEAR + rightEAR) / 2.0

            if ear < EAR_THRESHOLD:
                COUNTER += 1

                if COUNTER >= 20:
                    if not ALARM_ON:
                        ALARM_ON = True
                        sound_alarm()

                    cv2.putText(frame, "DROWSINESS ALERT!", (10, 30),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            else:
                COUNTER = 0
                ALARM_ON = False

            cv2.putText(frame, f"EAR: {ear:.2f}", (300, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        cv2.namedWindow("Drowsiness Detection", cv2.WINDOW_NORMAL)
        cv2.imshow("Drowsiness Detection", frame)
        cv2.waitKey(1)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
