from flask import Flask, render_template, request, jsonify
import tensorflow as tf
import numpy as np
from PIL import Image
import base64
import io
import cv2

app = Flask(__name__)

# Load trained model
model = tf.keras.models.load_model("mnist_model.keras")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = request.json["image"]
    data = data.split(",")[1]

    image = Image.open(
        io.BytesIO(base64.b64decode(data))
    ).convert("L")

    image = np.array(image)

    # Invert colors (black digit -> white digit)
    image = 255 - image

    # Crop the digit
    coords = cv2.findNonZero(image)

    if coords is not None:
        x, y, w, h = cv2.boundingRect(coords)
        image = image[y:y+h, x:x+w]

    # Resize to 20x20
    image = cv2.resize(image, (20, 20), interpolation=cv2.INTER_AREA)

    # Create a 28x28 black image
    final = np.zeros((28, 28), dtype=np.uint8)

    # Place the digit in the center
    final[4:24, 4:24] = image

    # Normalize
    final = final.astype("float32") / 255.0

    # Model input shape
    final = final.reshape(1, 28, 28)

    prediction = model.predict(final, verbose=0)

    digit = int(np.argmax(prediction))
    confidence = float(np.max(prediction))

    return jsonify({
        "digit": digit,
        "confidence": round(confidence * 100, 2)
    })


if __name__ == "__main__":
    app.run(debug=True)