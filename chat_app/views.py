from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Room, Message


# Create your views here.

#Chat_app Home view

def home(request):
    return render(request, 'chat_app/home.html')

#Sign Up view

def signup_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username alreay exists")
            return redirect('signup')
        
        user = User.objects.create_user(
            username=username,
            email= email,
            password = password
        )

        user.save()

        messages.success(request, "Account created successfully")
        return redirect('home')
    return render(request, 'chat_app/signup.html')


#Login View
def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successfully')
            return redirect('home')

        else:
            messages.error(request, 'Invalid user or password')
            return redirect('login')
    return render(request, 'chat_app/login.html')

# Logout view 
def logout_page(request):
    logout(request)
    messages.success(request, 'Logout Successfully')
    return redirect('login')

# Rooms view
@login_required(login_url='login')
def rooms_page(request):
    rooms = Room.objects.all()
    context = {
        "rooms" : rooms
    }
    return render(request, 'chat_app/rooms.html', context)

#Room Detail view
@login_required(login_url='login')
def room_detail(request, id):

    room = get_object_or_404(Room, id=id)

    message_data = Message.objects.filter(
        room=room
    ).order_by('created_at')

    if request.method == "POST":

        message = request.POST.get('message')

        Message.objects.create(
            room=room,
            message=message,
            user=request.user
        )

        return redirect('room_detail', id=room.id)

    context = {
        "room": room,
        "message_data": message_data
    }

    return render(
        request,
        'chat_app/room_detail.html',
        context
    )