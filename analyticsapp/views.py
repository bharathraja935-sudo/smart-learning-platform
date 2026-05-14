from django.shortcuts import render, redirect
from .models import Register

def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        password = request.POST['password']

        Register.objects.create(
            name=name,
            email=email,
            password=password
        )

    return render(request, 'register.html')


def login(request):

    if request.method == 'POST':

        email = request.POST['email']
        password = request.POST['password']

        user = Register.objects.filter(
            email=email,
            password=password
        )

        if user.exists():
            return redirect('/dashboard/')

        else:
            return render(request,
                        'login.html',
                        {'error':'Invalid Email or Password'})

    return render(request, 'login.html')
def dashboard(request):
    return render(request, 'dashboard.html')
def courses(request):
    return render(request, 'courses.html')
def profile(request):
    return render(request, 'profile.html')
def quiz(request):
    return render(request, 'quiz.html')
def certificate(request):
    return render(request, 'certificate.html')
def about(request):
        return render(request, 'about.html')
def chatbot(request):

    response = ""

    if request.method == 'POST':

        question = request.POST.get('question').lower()

        if "ai" in question:
            response = "AI means Artificial Intelligence. It helps machines think smart."

        elif "python" in question:
            response = "Python is a popular programming language used for AI and web development."

        elif "machine learning" in question:
            response = "Machine Learning is a part of AI that helps systems learn from data."

        else:
            response = "Sorry, I can answer only AI, Python, and Machine Learning questions."

    return render(request,
                'chatbot.html',
                {'response': response})
def analytics(request):
    return render(request, 'analytics.html')
def contact(request):

    success = ""

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        success = "Message Sent Successfully!"

    return render(
        request,
        'contact.html',
        {'success': success}
    )
    
    
    

