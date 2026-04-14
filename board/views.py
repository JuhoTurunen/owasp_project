from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Message

def index(request):
    messages = Message.objects.all()
    return render(request, 'board/index.html', {'messages': messages})

@login_required
def post_message(request):
    if request.method == 'POST':
        content = request.POST.get('content')
        Message.objects.create(content=content, author=request.user)
        return redirect('index')
    return redirect('index')

def search_messages(request):
    query = request.GET.get('q', '')
    
    # VULNERABLE: Uses raw SQL with string concatenation enabling SQL injection
    messages = Message.objects.raw(f"SELECT * FROM board_message WHERE content LIKE '%{query}%'")
    
    # FIX:
    # messages = Message.objects.filter(content__icontains=query)
    
    return render(request, 'board/index.html', {'messages': messages})

@login_required
def delete_message(request, message_id):
    # VULNERABLE: Lacks ownership check before deletion enabling broken access control
    message = Message.objects.get(id=message_id)
    message.delete()
    
    # FIX:
    # if message.author != request.user:
    #     return HttpResponseForbidden("You cannot delete someone else's message.")
    # message.delete()
    return redirect('index')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'board/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'board/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('index')
