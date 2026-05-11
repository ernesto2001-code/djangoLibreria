from django.shortcuts import get_object_or_404, render, redirect

from catalogo_libros.models import Libros
from catalogo_libros.forms import LibrosForm
from django.contrib import messages 
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def listaLibros(request):
    libros = Libros.objects.all()
    return render(request, 'catalogo/lista_libros.html', 
                  {'libros': libros})
def detalle_libro(request, id):
    libro = get_object_or_404(Libros, id=id)
    return render(request, 'catalogo/detalle_libros.html', {'libro': libro})

@login_required
def crearLibro(request):
    form = LibrosForm() # Limpiar el formulario después de guardar
    if request.method == 'POST':
        action = request.POST.get('action') # saber que boton presiono 
        if action == 'logout':
            logout(request)
            return redirect('login')
        elif action == 'guardar': 
            form = LibrosForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, 'Libro creado exitosamente.')
                return redirect('crearLibro') # esto es del url name de la lista de libros
            else: 
                print(form.errors)
                messages.error(request, 'Error al crear un libro. ')    
    else:
        form = LibrosForm()
    return render(request, 'catalogo/crear_libro.html',
                        {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username , password=password)

        if user is not None:
            login(request, user)
            return redirect('crearLibro')
        else: 
            messages.error(request, 'Usuario / contraseña inválidos')
    return render(request, 'catalogo/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')