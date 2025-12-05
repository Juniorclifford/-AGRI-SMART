from django.shortcuts import render, redirect
from .models import Contact
from.form import RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

#public
def home(request):
    return render(request, 'public/index.html')

def about(request):
    return render(request, 'public/about.html')

def diseases(request):
    return render(request, 'public/diseases.html')

def ai_detection(request):
    prediction = None

    if request.method == "POST":
        image = request.FILES.get("image")

        if image:
            # TODO: Replace this with your actual model inference
            prediction = "Healthy — No disease detected."

    return render(request, "public/ai_detection.html", {"prediction": prediction})



def contact(request):
    # when user clicks on the submit button 
    if request.method=="POST":
        
        # get the values the user typed in the form
        fname=request.POST.get('fname')
        email=request.POST.get('email')
        msg=request.POST.get('msg')
        
          # return the data to the template
        Contact.objects.create(fname=fname, email=email, msg=msg)
        
#    when user visit the page
    return render(request, 'public/contact.html')


# users




# Auth
def register_user(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('user_home')
    return render(request, 'public/register.html', {"form": form})

def login_user(request):
    error = None
    if request.user.is_authenticated: #when user already login, user can able to access dashboard without login again
        return redirect('user_home')
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('user_home')
        else:
            error = "Invalid credentials"
    return render(request, 'public/login.html', {"error": error})


def logout_user(request):
    logout(request)
    return redirect('home')

@login_required(login_url='login')
def user_home(request):
    return render(request, 'user/home.html')


# After user login
@login_required(login_url='login')
def dashboard(request):
    return render(request, 'user/dashboard.html')

@login_required
def profile(request):
    return render(request, 'user/profile.html')

@login_required
def edit_profile(request):
    from .form import ProfileForm
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'user/edit_profile.html', {"form": form})

