from django.conf import settings
from django import forms


class ScanUploadForm(forms.Form):
    image = forms.FileField(
        label="Chest X-ray image",
        widget=forms.FileInput(
            attrs={
                "accept": "image/jpeg,image/png",
                "id": "scan-upload",
            }
        ),
    )

    def clean_image(self):
        image = self.cleaned_data["image"]
        if image.size > settings.MAX_UPLOAD_SIZE:
            raise forms.ValidationError("Please upload an image smaller than 10 MB.")
        if image.content_type not in {"image/jpeg", "image/png"}:
            raise forms.ValidationError("Please upload a JPEG or PNG image.")
        return image
