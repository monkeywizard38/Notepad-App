from django.shortcuts import render, redirect, get_object_or_404
from .models import * 
from .forms import * 
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
#This is for creating an account, in which we use the default django user creation form.
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            #After creating an account, we want users to log into their accounts.  
            return redirect('login')  
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def addNote(request):
    form = CreateNote()
    if request.method == 'POST':
        form = CreateNote(request.POST)
        if form.is_valid():
            
            forum_instance = form.save(commit=False) 
            forum_instance.user = request.user
            forum_instance.save()
            
            
            return redirect('/')
    context = {'form': form}  # pass category to template if needed
    return render(request, 'addNote.html', context)

    

@login_required
def editNote(request):
    note = get_object_or_404(Note, id=note_id, user=request.user)
    if request.method == 'POST':
        form = CreateNote(request.POST)
        if form.is_valid():
            
            forum_instance = form.save(commit=False) 
            forum_instance.user = request.user
            forum_instance.save()
            
            
            return redirect('/')
    context = {'form': form}  # pass category to template if needed
    return render(request, 'addNote.html', context)