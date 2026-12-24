from django.conf import settings
from django.shortcuts import render

from .forms import ScanUploadForm
from .prediction import ModelUnavailableError, predict_image


def index(request):
    form = ScanUploadForm()
    result = None
    error = None

    if request.method == "POST":
        form = ScanUploadForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                result = predict_image(
                    form.cleaned_data["image"], settings.MODEL_PATH
                )
            except ModelUnavailableError as exc:
                error = str(exc)
        else:
            error = "Please choose a valid JPEG or PNG X-ray image."

    return render(
        request,
        "scanner/index.html",
        {"form": form, "result": result, "error": error},
    )
