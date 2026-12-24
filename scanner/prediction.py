from pathlib import Path

import numpy as np
from PIL import Image


class ModelUnavailableError(RuntimeError):
    pass


def _model_path(model_path):
    path = Path(model_path)
    if not path.is_file() or path.stat().st_size == 0:
        raise ModelUnavailableError(
            "The CNN model file is missing or empty. Add a valid cnn_model.keras file "
            "to the models folder."
        )
    return path


def predict_image(uploaded_image, model_path):
    path = _model_path(model_path)

    try:
        from tensorflow.keras.models import load_model
    except ImportError as exc:
        raise ModelUnavailableError(
            "TensorFlow is not installed in this Python environment."
        ) from exc

    try:
        model = load_model(path)
        image = Image.open(uploaded_image).convert("RGB")
        input_shape = model.input_shape
        height, width = input_shape[1], input_shape[2]
        channels = input_shape[3]

        if channels == 1:
            image = image.convert("L")
        image = image.resize((width, height))
        array = np.asarray(image, dtype=np.float32) / 255.0
        if channels == 1:
            array = np.expand_dims(array, axis=-1)
        array = np.expand_dims(array, axis=0)

        probabilities = model.predict(array, verbose=0)[0]
        if probabilities.size == 1:
            pneumonia_probability = float(probabilities[0])
        else:
            pneumonia_probability = float(probabilities[1])

        return {
            "label": "Pneumonia" if pneumonia_probability >= 0.5 else "Normal",
            "confidence": round(
                max(pneumonia_probability, 1 - pneumonia_probability) * 100, 1
            ),
        }
    except ModelUnavailableError:
        raise
    except Exception as exc:
        raise ModelUnavailableError(
            "The uploaded image could not be analyzed with the available model."
        ) from exc
