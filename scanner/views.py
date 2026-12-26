from django.conf import settings
from django.shortcuts import render

from .forms import ScanUploadForm
from .prediction import ModelUnavailableError, predict_image

def home(request):
    return render(request, 'scanner/home.html')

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




from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.decorators import login_required
from .models import User


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = User.objects.get(username=username)

            # Check hashed password or upgrade an old plain-text password
            if check_password(password, user.password):
                valid = True

            elif user.password == password:
                valid = True
                user.password = make_password(password)
                user.save(update_fields=['password'])

            else:
                valid = False

            if valid:
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                request.session['name'] = user.name

                return redirect('dashboard')

            messages.error(request, 'Invalid username or password')

        except User.DoesNotExist:
            messages.error(request, 'Invalid username or password')

    return render(request, 'scanner/login.html')


def dashboard(request):

    if not request.session.get('user_id'):
        return redirect('login')

    return render(request, 'scanner/dashboard.html')


def logout_view(request):

    request.session.flush()

    return redirect('login')


from .models import Admin
from django.shortcuts import render, redirect
from django.contrib import messages

def admin_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            admin = Admin.objects.get(username=username)

            if check_password(password, admin.password):

                request.session['admin_id'] = admin.id
                request.session['admin_name'] = admin.name

                return redirect('admin_dashboard')

            else:
                messages.error(request, 'Invalid password')

        except Admin.DoesNotExist:
            messages.error(request, 'Admin account not found')

    return render(request, 'scanner/admin_login.html')

def admin_dashboard(request):

    if 'admin_id' not in request.session:
        return redirect('admin_login')

    return render(request, 'scanner/admin_dashboard.html')

def admin_logout(request):
    request.session.flush()
    return redirect('admin_login')