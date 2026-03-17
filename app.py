from flask import Flask, render_template, Response
from drowsiness import detect_drowsiness

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():  # Function name MUST match url_for('video')
    return Response(detect_drowsiness(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    print("Starting Flask Server...")
    print(app.url_map)  # THIS will show all routes
    app.run(debug=True)
