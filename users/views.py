from django.shortcuts import redirect, render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# Create your views here.
def signup_view(requests):
    if requests.method == "POST":
        form = UserCreationForm(requests.POST)
        if form.is_valid():
            user = form.save()
            login(requests, user)
            return redirect("home")
    else:
        form = UserCreationForm() 

    return render(requests, "register.html", {"form" : form})
