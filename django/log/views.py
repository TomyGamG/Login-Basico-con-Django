from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Post
from .forms import PostForm


def index(request):
    return render(request, "log/index.html")
    
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not username or not password or not confirm_password:
            messages.error(request, "Todos los campos son obligatorios.")
            return render(request, 'log/registro.html')

        if password != confirm_password:
            messages.error(request, "Las contraseñas no coinciden.")
            return render(request, 'log/registro.html')

        # Crear el usuario
        user = User.objects.create_user(username=username, password=password)
        user.save()


        messages.success(request, "Usuario creado con éxito.")
        return redirect('loggin')

    return render(request, 'log/registro.html')

def loggin(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Usuario o contraseña incorrectos")
    return render(request, "log/login.html")

def logout(request):
    return redirect('index')

@login_required
def home(request):
    posts = Post.objects.filter(autor=request.user).order_by('-fecha_creacion')  # Solo del usuario
    return render(request, 'log/home.html', {'posts': posts})

@login_required
def nuevo_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'log/nuevo_post.html', {'form': form})