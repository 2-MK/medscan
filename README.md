# MedScan

A local Django webpage for uploading and analyzing chest X-ray images with a
CNN model.

## Run locally

```powershell
python -m pip install -r requirements.txt
python manage.py runserver
```

Open http://127.0.0.1:8000/.

Place a valid Keras model at `models/cnn_model.keras`. The included model file
is currently empty, so the interface will clearly report that analysis is
unavailable until a valid model is added.