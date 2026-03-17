import cv2
import pyttsx3

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty('rate', 160)    # speed of voice
engine.setProperty('volume', 1.0)  # max volume

def speak_alert():
    # Original voice alert
    engine.say("Wake up! You are feeling drowsy")
    engine.runAndWait()

def detect_drowsiness():
    cap = cv2.VideoCapture(0)
    closed_eyes_count = 0
    frame_number = 0  # New feature: count frames

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame_number += 1  # Count frames
        closed_eyes_count += 1

        # Trigger alert every 100 frames
        if closed_eyes_count > 100:
            speak_alert()  # Voice alert works exactly as before
            closed_eyes_count = 0

        # Overlay text on video
        cv2.putText(frame, f"Frame: {frame_number}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
        if closed_eyes_count > 90:
            cv2.putText(frame, "DROWSINESS ALERT!", (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

        # Encode frame for Flask streaming
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
