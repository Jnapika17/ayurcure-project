import google.generativeai as genai
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import Consultation
from .forms import SymptomForm

# Initialize the Gemini AI model. Replace with your own key or use environment variables.
# SECURITY TIP: In a real production environment, use a .env file or environment variables.
genai.configure(api_key="AIzaSyA47WclPRCTYDVyCLtGnxlTkrZK_vahfPk")

# 1. Landing View: The initial page for unauthenticated users.
def landing_view(request):
    # If the user is already logged in, send them straight to the chat.
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'landing.html')

# 2. Registration View: Handles user signup.
def register_view(request):
    if request.method == "POST":
        # Create a form instance with the data submitted by the user.
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # Save the new user and log them in automatically.
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        # If it's a GET request, just show the empty registration form.
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

# 3. Chat/Recommendation View: This is the core logic.
@login_required(login_url='login')
def chat_view(request):
    # Fetch all past consultations for the logged-in user to show in the sidebar.
    history = Consultation.objects.filter(
        user=request.user
    ).order_by('-created_at')

    result = None
    form = SymptomForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user_symptoms = form.cleaned_data['symptoms']

        try:
            # Use Gemini AI to generate a recommendation based on the user's symptoms.
            model = genai.GenerativeModel('gemini-pro')
            prompt = f"""
            You are an expert Ayurvedic practitioner. A patient is reporting the following symptoms or concerns: "{user_symptoms}"
            
            Please provide a detailed recommendation including:
            1. Ayurvedic herbs/spices recommended.
            2. Preparation method (how to make or consume).
            3. Dosage guidance (how much and how often).
            4. Benefits of this remedy.
            5. Important precautions or when to see a doctor.
            
            Format the response clearly with headings. Keep the tone professional, helpful, and traditional.
            """
            response = model.generate_content(prompt)

            if response.text:
                ai_recommendation = response.text

                # Save the interaction into the database for history tracking.
                Consultation.objects.create(
                    user=request.user,
                    symptoms=user_symptoms,
                    recommendation=ai_recommendation
                )

                result = ai_recommendation

        except Exception as e:
            # Handle potential AI API errors gracefully.
            print(f"AYURCURE_ERROR: {e}")
            result = f"I apologize, but I encountered an error while processing your request. Please try again later. (Error: {e})"

    return render(request, 'chat.html', {
        'history': history,
        'result': result,
        'form': form
    })

# 4. Detail View: Retrieves a specific consultation from history.
@login_required(login_url='login')
def consultation_detail(request, pk):
    # Fetch the specific consultation or return a 404 error if it doesn't exist.
    consultation = get_object_or_404(Consultation, pk=pk, user=request.user)
    
    # Still need the history list for the sidebar.
    history = Consultation.objects.filter(
        user=request.user
    ).order_by('-created_at')
    
    form = SymptomForm(initial={'symptoms': consultation.symptoms})
    
    return render(request, 'chat.html', {
        'history': history,
        'result': consultation.recommendation,
        'form': form
    })

# 5. Logout View: Handles logging out the user.
def logout_view(request):
    logout(request)
    return redirect('landing')

# 6. Home View: For viewing home.html directly
@login_required(login_url='login')
def home_view(request):
    history = Consultation.objects.filter(user=request.user).order_by('-created_at')
    form = SymptomForm()
    return render(request, 'home.html', {'history': history, 'form': form})
