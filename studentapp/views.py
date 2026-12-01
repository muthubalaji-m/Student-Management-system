from django.shortcuts import render, redirect 
from .models import Student 
def home(request): 
    return render(request, 'home.html') 
def add_student(request): 
    if request.method == "POST": 
        name = request.POST['name'] 
        roll = request.POST['roll'] 
        dept = request.POST['dept'] 
        year = request.POST['year'] 
        Student.objects.create( 
           name=name, 
           roll_no=roll, 
           department=dept, 
           year=year 
           ) 
        return redirect('view') 
    return render(request, 'add.html') 
def view_students(request): 
    students = Student.objects.all() 
    return render(request, 'view.html', {'students': students}) 
def edit_student(request, id): 
    student = Student.objects.get(id=id) 
    if request.method == "POST": 
        student.name = request.POST['name'] 
        student.roll_no = request.POST['roll'] 
        student.department = request.POST['dept'] 
        student.year = request.POST['year'] 
        student.save() 
        return redirect('view') 
    return render(request, 'edit.html', {'student': student}) 
def delete_student(request, id): 
    student = Student.objects.get(id=id) 
    student.delete() 
    return redirect('view') 