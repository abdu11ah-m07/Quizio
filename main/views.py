from django.shortcuts import render,redirect
from . import models
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
# Create your views here.
def main(request):
    quiz = models.Quiz.objects.all()[:1]
    b_quizes = models.Quiz.objects.all().order_by('-id')[:3]
    context ={
        'quiz' : quiz,
        'b_quizes' : b_quizes
    }
    return render(request,'index.html',context)
def signin(request):
    if request.method=='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if password =='': 
            messages.error(request,'password cannot be empty')
        elif username =='':
            messages.error(request,'username cannot be empty')
        else:
            user = authenticate(request, username=username, password=password)
            if user is None:
                messages.error(request,'User Could not be found')
            else:
                login(request, user)  
                messages.success(request,"Logged In...") 
                return redirect('main')
            
    return render(request,'login.html')
def signup(request):
    if request.method =='POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        print (username)
        user = User.objects.filter(username=username).exists()
        if user:
            messages.error(request,'Username Already exists')
        elif email =='':
            messages.error(request,'Email cannot be empty')
        elif password =='': 
            messages.error(request,'password cannot be empty')
        elif username =='':
            messages.error(request,'username cannot be empty')
        elif username and email and password:
            User.objects.create_user(username=username,email=email,password=password)  
            messages.success(request,'User Created!')
   
    return redirect('signin')             
  
def signout(request):
    logout(request)
    messages.success(request,'Logged Out!')
    return redirect('main')
def quizz(request , id):
    current = models.Quiz.objects.get(id=id)
    context ={
        'current':current
    }
    if request.method=='POST':
        questions=models.Quiz.objects.get(id=id)
        score = 0
        total = 5
        correct = 0
        wrong = 0
        if questions.ans_1 == request.POST.get('q1'):
            score+=10
            correct+=1
        else:
            wrong+=1
        if questions.ans_2 == request.POST.get('q2'):
            score+=10
            correct+=1
        else:
            wrong+=1
        if questions.ans_3 == request.POST.get('q3'):
            score+=10
            correct+=1
        else:
            wrong+=1
        if questions.ans_4 == request.POST.get('q4'):
            score+=10
            correct+=1
        else:
            wrong+=1
        if questions.ans_5 == request.POST.get('q5'):
            score+=10
            correct+=1
        else:
            wrong+=1
        timer = request.POST.get('timer')
        percent = correct/total *100
        context = {
            'timer' : timer,
            'score' : score,
            'total' : total,
            'wrong' : wrong,
            'correct' : correct,  
            'percent' : percent         
            }
        print(score)
        return render(request , 'result.html', context)
    else:
        return render(request, 'quiz.html',context)
def search(request):
        return render(request,'search.html')
def search_q(request):
    q = request.GET.get('q','')
    if q is not None:
        quiz =  models.Quiz.objects.filter(title__contains=q)
    else:
        quiz = models.Quiz.objects.all()

    context = {
                "quiz" : quiz
               }
    return redirect(request,'search.html', context)
