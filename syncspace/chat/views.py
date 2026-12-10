from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login
from .models import Room, Message
from .forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required

def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            return redirect('login')

    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('room_entry')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)

            request.session['username'] = user.username

            return redirect('room_entry')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


@login_required(login_url='login')
def room_entry_view(request):
    if request.method == 'POST':
        room_name = request.POST.get('room_name', '').upper().strip()

        if room_name:
            username = request.user.username

            request.session['username'] = username
            request.session['room_name'] = room_name

            Room.objects.get_or_create(name=room_name)

            return redirect('chat', room_name=room_name)

    return render(request, 'room_entry.html')


@login_required(login_url='login')
def logout_view(request):
    auth_logout(request)
    return redirect('login')

@login_required(login_url='login')
def chat_view(request, room_name):
    username = request.user.username

    room_name = room_name.upper()
    
    try:
        room = Room.objects.get(name= room_name)
        messages = Message.objects.filter(room=room).order_by('-timestamp')[:50]

    except Room.DoesNotExist:
        messages=[]

    formatted_messages = []
    for message in messages:
        formatted_messages.append({
            'username': message.username,
            'content': message.content,
            'timestamp': message.timestamp,
            'is_system': message.username == 'System',
            'is_current_user': message.username == username
        })

    context = {
        'room_name': room_name,
        'username': username,
        'messages': list(reversed(formatted_messages))
    }

    return render(request, 'chat.html', context)

