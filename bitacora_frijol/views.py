from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from datetime import date


from django.contrib.auth.models import User
from django.contrib import messages
from .models import Usuario, Planta, Bitacora, Seguimiento
from django.contrib.auth import get_user_model
from django.db.models import Q

from .forms import SeguimientoForm



User = get_user_model()


# Vista para el registro
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.warning(request, "Las contraseñas no coinciden.")
            return render(request, 'register.html', {})  # PASAR request implícitamente

        if User.objects.filter(username=username).exists():
            messages.warning(request, "El usuario ya existe.")
            return render(request, 'register.html', {})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        messages.success(request, "¡Usuario registrado exitosamente! Inicia sesión.")
        return redirect('login')

    return render(request, 'register.html', {}) 

# Vista para el login
def login_view(request):
    if request.method == 'POST':
        login_input = request.POST.get('username')  # puede ser username o email
        password = request.POST.get('password')

        # Buscar usuario por username o email
        user_obj = User.objects.filter(Q(username=login_input) | Q(email=login_input)).first()
        print("user_obj:", user_obj)

        if user_obj:
            user = authenticate(request, username=user_obj.username, password=password)
            if user:
                login(request, user)
                return redirect('home')

        messages.error(request, "Usuario o contraseña incorrectos.")
        return redirect('login')

    return render(request, 'login.html')


    
# Vista para cerrar sesión
def logout_view(request):
    logout(request)
    return redirect('login')

# Vista principal (después del login)
def home_view(request):
    plantas = Planta.objects.all()  # Obtener todas las plantas registradas
    return render(request, 'home.html', {'plantas': plantas})

# Vista para crear una nueva bitácora
def crear_bitacora(request, planta_id):
    planta = get_object_or_404(Planta, id=planta_id)
    usuario = Usuario.objects.get(user=request.user)

    if request.method == 'POST':
        descripcion_inicial = request.POST.get('descripcion_inicial')
        fecha_inicio = request.POST.get('fecha_inicio')

        nueva_bitacora = Bitacora.objects.create(
            descripcion_inicial=descripcion_inicial,
            fecha_inicio=fecha_inicio,
            usuario=request.user,
            planta=planta  # Se asocia automáticamente con la planta
        )

        # Crear seguimiento inicial
        Seguimiento.objects.create(
            bitacora=nueva_bitacora,
            dia=1,
            descripcion="Inicio de observación de la planta",
            altura=0,
            metodo_riego="Sin riego",
            observacion="Inicio de la bitácora",
            estado="Sin brote",
            cantidad_agua=0,
            fecha_riego=fecha_inicio
        )

        return redirect('bitacora_por_planta', planta_id=planta.id)

    return render(request, 'crear_bitacora.html', {'planta': planta})


#BITACORA POR PLANTA
def bitacora_por_planta(request, planta_id):
    planta = get_object_or_404(Planta, id=planta_id)
    bitacoras = Bitacora.objects.filter(planta=planta)
    return render(request, 'bitacora_por_planta.html', {'planta': planta, 'bitacoras': bitacoras})



# Vista para registrar un seguimiento
@login_required
def agregar_seguimiento(request, planta_id):
    # Obtener la planta
    planta = get_object_or_404(Planta, id=planta_id)

    # Buscar la bitácora existente, si no existe la crea con los campos obligatorios
    bitacora, created = Bitacora.objects.get_or_create(
        planta=planta,
        defaults={
            'nombre_frijol': f'Frijol {planta_id}',  # ejemplo de nombre
            'descripcion_inicial': 'Bitácora creada automáticamente',
            'fecha_inicio': date.today(),
            'usuario': request.user.usuario
        }
    )

    if request.method == 'POST':
        form = SeguimientoForm(request.POST, request.FILES)
        if form.is_valid():
            seguimiento = form.save(commit=False)
            seguimiento.bitacora = bitacora
            seguimiento.save()
            messages.success(request, f"🌿 Seguimiento agregado exitosamente para {planta.nombre}.")
            return redirect('bitacora_por_planta', planta_id=planta.id)
    else:
        form = SeguimientoForm()

    return render(request, 'registrar_seguimiento.html', {
        'form': form,
        'planta': planta,
        'bitacora': bitacora
    })


@login_required(login_url='/login/')
def registrar_planta(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        condiciones = request.POST.get("condiciones_iniciales")
        foto = request.FILES.get("foto_inicial")  # para el ImageField

        Planta.objects.create(
            nombre=nombre,
            condiciones_iniciales=condiciones,
            foto_inicial=foto
        )

        return redirect("plantas")  # o la URL que quieras
    return render(request, "registrar_planta.html")

# Vista para ver todas las plantas
def plantas_view(request):
    plantas = Planta.objects.all()  # Obtener todas las plantas registradas
    return render(request, 'plantas.html', {'plantas': plantas})

# Vista para ver todas las bitácoras
def bitacoras_view(request):
    bitacoras = Bitacora.objects.all()  # Obtener todas las bitácoras registradas
    return render(request, 'bitacoras.html', {'bitacoras': bitacoras})

def ver_grafica(request, planta_id):
    # Aquí iría la lógica para mostrar la gráfica de esa planta
    return render(request, 'grafica.html', {'planta_id': planta_id})

def detalle_bitacora(request, bitacora_id):
    bitacora = get_object_or_404(Bitacora, id=bitacora_id)
    seguimientos = Seguimiento.objects.filter(bitacora=bitacora)
    
    return render(request, 'detalle_bitacora.html', {
        'bitacora': bitacora,
        'seguimientos': seguimientos
    })



#FRIJOLES
