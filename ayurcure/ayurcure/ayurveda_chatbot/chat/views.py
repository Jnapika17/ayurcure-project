from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import ChatMessage  # ← add this
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages
from .ai_utils import get_ayurveda_response

# Dummy AI function (replace with real LLM later)
def get_ai_response(symptom):
    return f"""
Possible Dosha Imbalance: Kapha

Ayurvedic Medicine:
- Sitopaladi churna with honey

Diet Advice:
- Drink warm water
- Avoid cold foods

Lifestyle:
- Take steam inhalation

Note: Consult an Ayurvedic doctor if symptoms persist.
"""


def home(request):
    return render(request, "home.html")
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check if username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Try another.")
            return redirect("register")

        # Create user
        user = User.objects.create_user(username=username, password=password)

        # ✅ Auto login user
        login(request, user)

        messages.success(request, "Registration successful.")
        return redirect("dashboard")   # 🔥 Go directly to dashboard

    return render(request, "register.html")




def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("dashboard")   # ← same as register

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("home")


def chat_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    if request.method == "POST":
        message = request.POST["message"]
        ai_reply = get_ai_response(message)

        ChatMessage.objects.create(
            user=request.user,
            message=message,
            ai_reply=ai_reply,
        )

    chats = ChatMessage.objects.filter(user=request.user).order_by("created_at")
    return render(request, "chat.html", {"chats": chats})


def history_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    chats = ChatMessage.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "history.html", {"chats": chats})

from django.contrib.auth.decorators import login_required

@login_required
def dashboard_view(request):
    return render(request, "dashboard.html")
from django.shortcuts import render
from .models import ChatMessage

def chat_view(request):
    if request.method == "POST":
        user_message = request.POST.get("message")

        # 👉 Here AI connection will come
        ai_reply = get_ai_response(user_message)

        Chat.objects.create(
            user=request.user,
            message=user_message,
            ai_reply=ai_reply
        )

    chats = Chat.objects.filter(user=request.user)
    return render(request, "chat.html", {"chats": chats})


import openai
from django.conf import settings

openai.api_key = settings.OPENAI_API_KEY


def get_ai_response(message):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": message}]
    )
    return response.choices[0].message["content"]




@login_required
def history_view(request):
    return render(request, "history.html")

# Create your views here.
