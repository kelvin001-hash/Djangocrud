from django.contrib import messages
from django.shortcuts import render,redirect,get_object_or_404

from .forms import StudentForm
from .models import Student

# Create your views here.
def index(request):
    return render(request, "users/index.html")
#crud
#c-create-create a record
def create_student(request):
    form=StudentForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Student Created")
            return redirect('students')

    return render(request, "admin/studentform.html", {"form":form})
#r-read-read data from db
def students(request):
    records=Student.objects.all()
    return render(request, "admin/admindashboard.html",{"records":records})
#u-update-update an existing record
def update_student(request,id):
    student=get_object_or_404(Student,pk=id)
    form=StudentForm(request.POST or None,instance=student)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('students')

    return render(request, "admin/studentform.html", {"form":form})
