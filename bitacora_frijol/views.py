from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Usuario, Planta, Bitacora, Seguimiento
from .forms import SeguimientoForm


# Vista para el login
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Redirige a la página principal después del login
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    return render(request, 'login.html')

# Vista para el registro
def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'El nombre de usuario ya está en uso')
            elif User.objects.filter(email=email).exists():
                messages.error(request, 'El correo electrónico ya está en uso')
            else:
                user = User.objects.create_user(username=username, email=email, password=password)
                user.save()
                messages.success(request, 'Usuario registrado exitosamente')
                return redirect('login')
        else:
            messages.error(request, 'Las contraseñas no coinciden')
    return render(request, 'register.html')

# Vista para cerrar sesión
def logout_view(request):
    logout(request)
    return redirect('login')

# Vista principal (después del login)
def home_view(request):
    plantas = Planta.objects.all()  # Obtener todas las plantas registradas
    return render(request, 'home.html', {'plantas': plantas})

# Vista para crear una nueva bitácora
def crear_bitacora(request):
    if request.method == 'POST':
        nombre_frijol = request.POST.get('nombre_frijol')
        descripcion_inicial = request.POST.get('descripcion_inicial')
        fecha_inicio = request.POST.get('fecha_inicio')
        planta_id = request.POST.get('planta')  # Obtener la planta seleccionada
        planta = Planta.objects.get(id=planta_id)

        usuario = Usuario.objects.get(user=request.user)

        nueva_bitacora = Bitacora.objects.create(
            nombre_frijol=nombre_frijol,
            descripcion_inicial=descripcion_inicial,
            fecha_inicio=fecha_inicio,
            usuario=usuario,
            planta=planta  # Asociar la planta
        )

        Seguimiento.objects.create(
            bitacora=nueva_bitacora,
            dia=1,
            descripcion="Frijol sin brote",
            altura=0,
            metodo_riego="Sin riego",
            observacion="Inicio de la bitácora",
            estado="Sin brote",
            cantidad_agua=0,
            fecha_riego=fecha_inicio
        )

        return redirect('home')
    plantas = Planta.objects.all()  # Enviar las plantas al formulario
    return render(request, 'crear_bitacora.html', {'plantas': plantas})

# Vista para registrar un seguimiento
def registrar_seguimiento(request, bitacora_id):
    # ✅ Usar id_bitacora en lugar de id
    bitacora = get_object_or_404(Bitacora, id_bitacora=bitacora_id)

    if request.method == 'POST':
        form = SeguimientoForm(request.POST, request.FILES)
        if form.is_valid():
            seguimiento = form.save(commit=False)
            seguimiento.bitacora = bitacora
            seguimiento.save()
            # ✅ Redirigir correctamente según tu URL actual
            return redirect('bitacoras')
    else:
        form = SeguimientoForm()

    return render(request, 'registrar_seguimiento.html', {'form': form, 'bitacora': bitacora})

# Vista para registrar una planta
def registrar_planta(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        condiciones_iniciales = request.POST.get('condiciones_iniciales')
        num_hojas = request.POST.get('num_hojas')
        foto_inicial = request.FILES.get('foto_inicial')  # Obtener la foto
        nombre_cliente = request.user.usuario.nombre  # Usar el nombre del usuario autenticado

        # Crear la planta en la base de datos
        Planta.objects.create(
            nombre=nombre,
            condiciones_iniciales=condiciones_iniciales,
            num_hojas=num_hojas,
            nombre_cliente=nombre_cliente,
            foto_inicial=foto_inicial
        )

        return redirect('home')  # Redirige al home después de registrar la planta
    return render(request, 'registrar_planta.html')

# Vista para ver todas las plantas
def plantas_view(request):
    plantas = Planta.objects.all()  # Obtener todas las plantas registradas
    return render(request, 'plantas.html', {'plantas': plantas})

# Vista para ver todas las bitácoras
def bitacoras_view(request):
    bitacoras = Bitacora.objects.all()  # Obtener todas las bitácoras registradas
    return render(request, 'bitacoras.html', {'bitacoras': bitacoras})
