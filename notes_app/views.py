from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from .models import *
from .forms import NoteForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
import json
import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


# Create your views here.

# user = data.get('user')
#         title = data.get('title')
#         content = data.get('content')
#         created_at = data.get('created_at')
#         updated_at =data.get('updated_at')


#Athuntication of user

# Intro Page

def intro_page(request):
    return render(request, 'notes_app/IntroPage.html')





def login_to_app(request):

    if request.user.is_authenticated:
        return redirect('home-page')

    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        password = data.get('password')

        user = authenticate(request,username=username,password = password)

        if user is not None:
            login(request, user)
            return redirect('home-page')
        else:
            messages.error(request,'Invalid password or username')
            return redirect('login-page')
        
    
    return render(request,'notes_app/loginPage.html')


def register_to_app(request):

    if request.user.is_authenticated:
        return redirect('home-page')

    if request.method == 'POST':
        data = request.POST
        first_name = data.get('first_name')
        last_name = data.get('last_name')
        username = data.get('username')
        password = data.get('password')
        repassword = data.get('repassword')

        if User.objects.filter(username = username).exists():
            messages.error(request,'This username already exists. Please try something else.')
            return redirect('register-page')

        if(password == repassword):

            user = User.objects.create(
                username = username,
                first_name = first_name,
                last_name = last_name,
            )

            user.set_password(password)
            user.save()
            return redirect('login-page')
        else:
            messages.error(request,'Re-password does "NOT" match with passowrd ')
            return redirect('register-page')


    return render(request,'notes_app/registrationPage.html')



@login_required(login_url='/login-page/')
def logout_of_app(request):
    logout(request)
    return redirect('intro-page')

#Home Page views
@login_required(login_url='/login-page/')
def ren_home(request):
    notes = Note.objects.filter(user=request.user)
    context = {'queryset':notes}
    return render(request,'notes_app/homePage.html',context)


@login_required(login_url='/login-page/')
def create_note(request):

    form = NoteForm(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect('home-page')
        else:
            form = NoteForm()
            return redirect('add-note')

    return render(request,'notes_app/createNotes.html',{'form':form})


@login_required(login_url='/login-page/')
def delete_note(request,id):
    query = Note.objects.get(id = id)
    query.delete()
    return redirect('home-page')



@login_required(login_url='/login-page/')
def update_note(request,id):
    note = get_object_or_404(Note,id = id)
    
    if request.method =='POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('home-page')
    else:
        form = NoteForm(instance=note)
    context = {'form':form}
    return render(request,'notes_app/update_Notes.html',context)

def search_note(request):
    query = Note.objects.filter(user=request.user)
    if request.GET.get('search'):
        query = query.filter(title__icontains= request.GET.get('search'))

    context = {'queryset':query}
    return render(request,'notes_app/homePage.html',context)

#Adding AI for the app

@csrf_exempt
def grammar_correction(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body.decode("utf-8"))
            text = data.get("text", "")

            # API_URL = "https://api-inference.huggingface.co/models/vennify/t5-base-grammar-correction"
            API_URL = "https://api-inference.huggingface.co/models/prithivida/grammar_error_correcter_v1"
            headers = {"Authorization": f"Bearer {settings.HF_TOKEN}"}
            payload = {"inputs": f"grammar: {text}"}

            response = requests.post(API_URL, headers=headers, json=payload)

            if response.status_code == 200:
                result = response.json()
                corrected_text = result[0]['generated_text']
                return JsonResponse({"corrected": corrected_text})
            else:
                return JsonResponse({"error": "API request failed", "details": response.text}, status=500)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "POST request required"}, status=400)



    





