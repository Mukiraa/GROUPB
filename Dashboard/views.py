from urllib import request

from django.shortcuts import render, redirect, get_object_or_404
from Dashboard.forms import RegisterForm
from django.contrib.auth import login
from .models import Student
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django_daraja.mpesa.core import MpesaClient
# Create your views here.
@login_required
def dashboard(request):
    students = Student.objects.all()
    return render(request, 'dashboard.html',{'students':students})
def add_student(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        course = request.POST.get("course")
        age = request.POST.get("age")
        gender = request.POST.get("gender")
        email = request.POST.get("email")
        Student.objects.create(
            name = name,
            course = course,
            age = age,
            gender = gender,
            email = email
        )
        return redirect("dashboard")
    return render(request, 'add_student.html') #Return to the daashboard after adding the student
def delete_student(request,id):
    student = get_object_or_404(Student,id=id)
    student.delete()
    return redirect('dashboard') #Redirect to the dashboard after deleting the student
def update_student(request,student_id):
    student = get_object_or_404(Student,id=student_id)
    if request.method == 'POST':
        student.name = request.POST.get("name")
        student.course = request.POST.get("course")
        student.age = request.POST.get("age")
        student.gender = request.POST.get("gender")
        student.email = request.POST.get("email")
        student.save()
        return redirect('dashboard')
    return render(request, "update_student.html", {'student' : student})
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) #Log in the user after successful registration
            return redirect('dashboard') # Redirect to the dashboard page after successful registration
    else:
        form = RegisterForm()
    return render (request, 'register.html', {'form': form})

def log_out_view(request):
    logout(request)
    return redirect('dashboard') # Redirect to the login page after logout
def mpesa_pay(request):
    if request.method == 'POST':
        try:
            phone = request.POST.get('phone_number')
            amount = int(request.POST.get('amount')) 
            client = MpesaClient()
            account_ref = "Emobilis Tech Institute"
            desc = "School Fee Payment"
            callback_url = "http://darajabmbili.herokuapp.com/express-payment"  # Replace with your actual callback URL
            response = client.stk_push(phone, amount, account_ref, desc, callback_url)
            return render(request, 'payment_form.html')
        except Exception as e:
            return render(request, 'payment_form.html')
    return render(request, 'payment_form.html')

           
