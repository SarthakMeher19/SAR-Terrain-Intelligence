# import os
# from flask import Flask, request, jsonify, send_file
# from flask_cors import CORS
# import uuid
# import cv2
# import numpy as np
# import tensorflow as tf
# from PIL import Image
# from tensorflow.keras.preprocessing import image # type: ignore
# import os
# from dotenv import load_dotenv
# import imghdr 

# # load env variables
# load_dotenv()

# app = Flask(__name__)
# model = tf.keras.models.load_model('models/generator_epoch_35.keras')
# classify_model = tf.keras.models.load_model('models/resnet_transfer_learning_model.keras')

# CORS_ORIGIN = os.environ.get('CORS_ORIGIN')
# CORS(app, origins=[CORS_ORIGIN])

# SIZE = 256
# CLASS_NAMES = ['agriculture', 'barrenland', 'grassland', 'urban']

# UPLOAD_FOLDER = "uploads"
# OUTPUT_FOLDER = "outputs"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['OUTPUT_FOLDER'] = OUTPUT_FOLDER

# def is_image(file):
#     file_type = imghdr.what(file)
#     return file_type in ['jpeg', 'png', 'gif', 'bmp', 'tiff', 'webp']

# @app.route('/colorize', methods=['POST'])
# def colorize():
#     # validation
#     if 'image' not in request.files:
#         return jsonify({"error": "No file part"}), 400
#     image = request.files['image']
#     if image.filename == '':
#         return jsonify({"error": "No selected file"}), 400
#     if not is_image(image):
#         return jsonify({"error": "Invalid file type. Only image files are allowed."}), 400

#     # save image to disk
#     image_path = os.path.join(app.config["UPLOAD_FOLDER"], str(uuid.uuid4()) + '-' + image.filename)
#     image.save(image_path)

#     # preprocessing the image
#     img = cv2.imread(image_path).astype('float32')
#     img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#     img = cv2.resize(img, (SIZE, SIZE))
#     img = img / 255.0
#     img = np.expand_dims(img, axis=0)

#     # prediction
#     prediction = model.predict(img)

#     # post processing the image
#     output_img = (prediction[0] * 255).astype("uint8")

#     # save processed image
#     output_filename = os.path.join(app.config["OUTPUT_FOLDER"], "colorized_" + image.filename)
#     cv2.imwrite(output_filename, cv2.cvtColor(output_img, cv2.COLOR_RGB2BGR))

#     return send_file(output_filename, mimetype='image/png')

# def preprocess_image(img):
#     img = img.resize((256, 256))
#     img = img.convert("RGB")
#     img_array = image.img_to_array(img)
#     img_array = np.expand_dims(img_array, axis=0)
#     img_array = img_array / 255.0
#     return img_array

# @app.route('/classify', methods=['POST'])
# def classify():
#     # validation
#     if 'image' not in request.files:
#         return jsonify({"error": "No file part"}), 400
#     image = request.files['image']
#     if image.filename == '':
#         return jsonify({"error": "No selected file"}), 400
#     if not is_image(image):
#         return jsonify({"error": "Invalid file type. Only image files are allowed."}), 400
    
#     img = Image.open(image.stream)
#     img_array = preprocess_image(img)

#     predictions = classify_model.predict(img_array)
#     predicted_class = CLASS_NAMES[np.argmax(predictions)]
#     confidence = float(np.max(predictions))

#     return jsonify({"class": predicted_class, "confidence": confidence})


# if __name__ == '__main__':
#     app.run(debug=True)

# import os
# from flask import Flask, request, jsonify, send_file
# from flask_cors import CORS
# import uuid
# import cv2
# import numpy as np
# import tensorflow as tf
# from PIL import Image
# from tensorflow.keras.preprocessing import image # type: ignore
# import os
# from dotenv import load_dotenv
# import imghdr 

# # load env variables
# load_dotenv()

# app = Flask(__name__)

# # --- MODEL LOADING ---
# # Load models using the paths from your .env file
# # NOTE: Make sure your .env file is correct!
# CLASSIFICATION_MODEL_PATH = os.environ.get('models/resnet_transfer_learning_model.keras')
# COLORIZATION_MODEL_PATH = os.environ.get('models/generator_epoch_35.keras')

# if not CLASSIFICATION_MODEL_PATH or not COLORIZATION_MODEL_PATH:
#     print("Error: Model paths not found in .env file.")
#     # You can still load the hardcoded models as a fallback
#     # classify_model = tf.keras.models.load_model('models/classification.keras')
#     # model = tf.keras.models.load_model('models/colorization-GAN-with-autoencoders-agri.keras')
# else:
#     print(f"Loading classification model from: {models/resnet_transfer_learning_model.keras}")
#     classify_model = tf.keras.models.load_model(models/resnet_transfer_learning_model.keras)
#     print(f"Loading colorization model from: {models/generator_epoch_35.keras}")
#     model = tf.keras.models.load_model(models/generator_epoch_35.keras)

# print("Models loaded successfully.")
# # ---------------------

# CORS_ORIGIN = os.environ.get('CORS_ORIGIN')
# CORS(app, origins=[CORS_ORIGIN])

# SIZE = 256
# CLASS_NAMES = ['agriculture', 'barrenland', 'grassland', 'urban']

# UPLOAD_FOLDER = "uploads"
# OUTPUT_FOLDER = "outputs"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['OUTPUT_FOLDER'] = OUTPUT_FOLDER

# def is_image(file):
#     # Read the first few bytes and reset the stream
#     header = file.read(512)
#     file.seek(0) 
#     file_type = imghdr.what(None, h=header)
#     return file_type in ['jpeg', 'png', 'gif', 'bmp', 'tiff', 'webp']

# @app.route('/colorize', methods=['POST'])
# def colorize():
#     # validation
#     if 'image' not in request.files:
#         return jsonify({"error": "No file part"}), 400
#     image = request.files['image']
#     if image.filename == '':
#         return jsonify({"error": "No selected file"}), 400
#     if not is_image(image):
#         return jsonify({"error": "Invalid file type. Only image files are allowed."}), 400

#     # save image to disk
#     image_path = os.path.join(app.config["UPLOAD_FOLDER"], str(uuid.uuid4()) + '-' + image.filename)
#     image.save(image_path)

#     # --- preprocessing the image ---
#     img = cv2.imread(image_path).astype('float32')
#     img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#     img = cv2.resize(img, (SIZE, SIZE))
#     # *** FIX 1: Normalize to [-1, 1] to match training ***
#     img = (img / 127.5) - 1.0
#     img = np.expand_dims(img, axis=0)

#     # prediction
#     prediction = model.predict(img)

#     # --- post processing the image ---
#     # *** FIX 2: Denormalize from [-1, 1] to [0, 255] ***
#     output_img = ((prediction[0] + 1) * 127.5).astype("uint8")

#     # save processed image
#     output_filename = os.path.join(app.config["OUTPUT_FOLDER"], "colorized_" + image.filename)
#     cv2.imwrite(output_filename, cv2.cvtColor(output_img, cv2.COLOR_RGB2BGR))

#     return send_file(output_filename, mimetype='image/png')

# def preprocess_image(img):
#     img = img.resize((256, 256))
#     img = img.convert("RGB")
#     img_array = image.img_to_array(img)
#     img_array = np.expand_dims(img_array, axis=0)
#     img_array = img_array / 255.0
#     return img_array

# @app.route('/classify', methods=['POST'])
# def classify():
#     # validation
#     if 'image' not in request.files:
#         return jsonify({"error": "No file part"}), 400
#     image = request.files['image']
#     if image.filename == '':
#         return jsonify({"error": "No selected file"}), 400
    
#     # *** FIX 3: Read the image stream, not the file object ***
#     img = Image.open(image.stream)
    
#     img_array = preprocess_image(img)

#     predictions = classify_model.predict(img_array)
#     predicted_class = CLASS_NAMES[np.argmax(predictions)]
#     confidence = float(np.max(predictions))

#     return jsonify({"class": predicted_class, "confidence": confidence})


# if __name__ == '__main__':
#     app.run(debug=True)

"""
Flask ML Backend - Classification + Colorization (production-friendly)
Requirements:
    pip install flask flask-cors python-dotenv pillow opencv-python-headless tensorflow numpy
Place in server/ and set .env with:
    CLASSIFICATION_MODEL_PATH=models/resnet_transfer_learning_model.keras
    COLORIZATION_MODEL_PATH=models/generator_epoch_35.keras
    CORS_ORIGIN=https://your-frontend.example.com  # optional
"""

import os
import io
import logging
import threading
import imghdr
import uuid
from typing import Optional

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
from PIL import Image
import numpy as np
import cv2
import tensorflow as tf
from tensorflow.keras.preprocessing import image as keras_image  # type: ignore

# -------------------- Config & Logging --------------------
load_dotenv()

LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()
logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s — %(levelname)s — %(name)s — %(message)s"
)
logger = logging.getLogger("ml-flask-backend")

# Flask / App config
app = Flask(__name__)

# Security / performance limits
MAX_CONTENT_LENGTH_MB = int(os.environ.get("MAX_CONTENT_LENGTH_MB", 10))
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH_MB * 1024 * 1024  # bytes

# CORS
CORS_ORIGIN = os.environ.get("CORS_ORIGIN")
if CORS_ORIGIN:
    CORS(app, origins=[CORS_ORIGIN])
    logger.info("CORS restricted to: %s", CORS_ORIGIN)
else:
    CORS(app)  # Careful: permissive; ok for dev only
    logger.warning("No CORS_ORIGIN set; allowing all origins (dev only).")

# Constants
SIZE = int(os.environ.get("SIZE", 256))  # image dimensions expected by models
CLASS_NAMES = ["agriculture", "barrenland", "grassland", "urban"]
ALLOWED_IMAGE_TYPES = {"jpeg", "png", "gif", "bmp", "tiff", "webp"}
UPLOAD_FILENAME_MAX_LEN = 240

# Model paths (via .env)
CLASSIFICATION_MODEL_PATH = os.environ.get("CLASSIFICATION_MODEL_PATH")
COLORIZATION_MODEL_PATH = os.environ.get("COLORIZATION_MODEL_PATH")

# Threading lock for model predict to be safe under WSGI multi-threading
model_lock = threading.Lock()

# -------------------- Utility functions --------------------
def is_image_file(file_storage) -> bool:
    """
    Quick header-based check for common image formats.
    Resets file pointer afterwards.
    """
    try:
        header = file_storage.read(512)
        file_storage.seek(0)
        file_type = imghdr.what(None, h=header)
        logger.debug("Detected image header type: %s", file_type)
        return file_type in ALLOWED_IMAGE_TYPES
    except Exception as e:
        logger.exception("Error when detecting image type: %s", e)
        return False

def sanitize_filename(name: str) -> str:
    safe = secure_filename(name)
    if len(safe) > UPLOAD_FILENAME_MAX_LEN:
        # keep file extension and shortened base
        base, ext = os.path.splitext(safe)
        safe = base[:UPLOAD_FILENAME_MAX_LEN - len(ext)] + ext
    return safe

def image_bytes_to_pil(file_storage) -> Image.Image:
    """
    Convert Flask FileStorage to a PIL Image. File pointer is assumed at 0.
    """
    try:
        img = Image.open(file_storage).convert("RGB")
        file_storage.seek(0)
        return img
    except Exception as e:
        logger.exception("Failed to open image as PIL: %s", e)
        raise

def pil_to_bytes(img: Image.Image, fmt: str = "PNG") -> io.BytesIO:
    bio = io.BytesIO()
    img.save(bio, fmt)
    bio.seek(0)
    return bio

def numpy_to_pil(arr: np.ndarray) -> Image.Image:
    """
    Convert a numpy array in uint8 RGB format to PIL.Image
    """
    return Image.fromarray(arr.astype("uint8"), "RGB")

# -------------------- Model loading --------------------
def load_keras_model(path: str, name: str) -> Optional[tf.keras.Model]:
    """
    Load a Keras model with compile=False (faster) and log errors.
    """
    try:
        logger.info("Loading %s model from: %s", name, path)
        model = tf.keras.models.load_model(path, compile=False)
        logger.info("%s model loaded successfully.", name)
        return model
    except Exception as e:
        logger.exception("Error loading %s model from %s: %s", name, path, e)
        return None

# Primary attempts to load from env; if missing/fails, try fallback filenames
classification_model = None
colorization_model = None

if CLASSIFICATION_MODEL_PATH:
    classification_model = load_keras_model(CLASSIFICATION_MODEL_PATH, "classification")

if COLORIZATION_MODEL_PATH:
    colorization_model = load_keras_model(COLORIZATION_MODEL_PATH, "colorization")

# Fallback default paths (local dev convenience)
if classification_model is None:
    fallback_class = "models/resnet_transfer_learning_model.keras"
    if os.path.exists(fallback_class):
        classification_model = load_keras_model(fallback_class, "classification (fallback)")
    else:
        logger.warning("Classification model not available. Prediction endpoint will return 503.")

if colorization_model is None:
    fallback_color = "models/generator_epoch_35.keras"
    if os.path.exists(fallback_color):
        colorization_model = load_keras_model(fallback_color, "colorization (fallback)")
    else:
        logger.warning("Colorization model not available. Endpoint will return 503.")

# -------------------- Preprocessing helpers --------------------
def preprocess_for_classification(pil_img: Image.Image, size: int = SIZE) -> np.ndarray:
    """
    Resize -> to-array -> expand dims, keeping raw pixel values in [0, 255].
    The ResNet50V2 transfer-learning model was trained on unscaled 0-255
    pixels. Dividing by 255 here makes every image look almost black to the
    model, which then predicts the same class ("grassland") for everything.
    """
    img = pil_img.resize((size, size))
    arr = keras_image.img_to_array(img).astype("float32")
    arr = np.expand_dims(arr, axis=0)
    return arr

def preprocess_for_colorization_cv(image_bgr: np.ndarray, size: int = SIZE) -> np.ndarray:
    """
    Convert BGR -> RGB -> Resize -> Normalize to [-1, 1] -> expand dims
    Many generator GANs expect [-1, 1].
    """
    # image_bgr expected as uint8 BGR (OpenCV)
    rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    rgb = cv2.resize(rgb, (size, size)).astype("float32")
    rgb = (rgb / 127.5) - 1.0
    rgb = np.expand_dims(rgb, axis=0)
    return rgb

# -------------------- Routes --------------------
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "classification_model_loaded": classification_model is not None,
        "colorization_model_loaded": colorization_model is not None
    }), 200

@app.route("/classify", methods=["POST"])
def classify():
    if classification_model is None:
        return jsonify({"error": "Classification model unavailable"}), 503

    if "image" not in request.files:
        return jsonify({"error": "No image file provided"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    if not is_image_file(file):
        return jsonify({"error": "Invalid image file type"}), 400

    filename = sanitize_filename(file.filename)
    logger.info("Classify request received for: %s", filename)

    try:
        pil_img = image_bytes_to_pil(file)
        arr = preprocess_for_classification(pil_img)

        # Thread-safe predict
        with model_lock:
            preds = classification_model.predict(arr)
        # The model already ends in a softmax layer; only apply softmax if the
        # output does not look like a probability distribution (i.e. logits).
        probs = np.asarray(preds[0] if preds.ndim == 2 else preds).reshape(-1)
        if np.any(probs < 0) or not np.isclose(probs.sum(), 1.0, atol=1e-3):
            probs = tf.nn.softmax(probs).numpy()

        top_index = int(np.argmax(probs))
        confidence = float(probs[top_index])

        predicted_label = CLASS_NAMES[top_index] if top_index < len(CLASS_NAMES) else str(top_index)

        logger.info("Prediction: %s (confidence: %.4f)", predicted_label, confidence)
        return jsonify({
            "class": predicted_label,
            "confidence": confidence,
            "raw_probabilities": probs.tolist()  # helpful for debugging / front-end
        }), 200

    except Exception as e:
        logger.exception("Classification failed: %s", e)
        return jsonify({"error": f"Classification failed: {str(e)}"}), 500

@app.route("/colorize", methods=["POST"])
def colorize():
    if colorization_model is None:
        return jsonify({"error": "Colorization model unavailable"}), 503

    if "image" not in request.files:
        return jsonify({"error": "No image file provided"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    if not is_image_file(file):
        return jsonify({"error": "Invalid image file type"}), 400

    filename = sanitize_filename(file.filename)
    logger.info("Colorize request received for: %s", filename)

    try:
        # Read into memory as bytes and convert to OpenCV image
        in_bytes = file.read()
        file.seek(0)
        np_arr = np.frombuffer(in_bytes, np.uint8)
        img_bgr = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        if img_bgr is None:
            raise ValueError("OpenCV failed to decode uploaded image")

        prep = preprocess_for_colorization_cv(img_bgr, size=SIZE)

        # prediction (thread-safe)
        with model_lock:
            pred = colorization_model.predict(prep)

        # Expected pred: (1, H, W, 3) with values roughly in [-1, 1]
        out = pred[0]
        # Denormalize from [-1,1] -> [0,255]
        out_img = ((out + 1.0) * 127.5)
        out_img = np.clip(out_img, 0, 255).astype("uint8")

        # Ensure correct shape and convert to PIL for return
        if out_img.shape[2] == 3:
            # out_img is RGB - convert to PIL directly
            pil_out = numpy_to_pil(out_img)
        else:
            # handle single-channel or other shapes defensively
            pil_out = numpy_to_pil(out_img.squeeze())

        bio = pil_to_bytes(pil_out, fmt="PNG")
        logger.info("Colorization successful for: %s", filename)
        return send_file(bio, mimetype="image/png", as_attachment=False, download_name=f"colorized_{filename}")

    except Exception as e:
        logger.exception("Colorization failed: %s", e)
        return jsonify({"error": f"Colorization failed: {str(e)}"}), 500

# -------------------- Error handlers --------------------
@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({"error": f"File too large. Max size is {MAX_CONTENT_LENGTH_MB} MB"}), 413

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def internal_error(e):
    logger.exception("Unhandled server error: %s", e)
    return jsonify({"error": "Internal server error"}), 500

# -------------------- Run --------------------
if __name__ == "__main__":
    # Debug True is convenient for local development; turn off in production.
    logger.info("Starting Flask app (development mode).")
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
