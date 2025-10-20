from django.shortcuts import render, redirect, get_object_or_404
from .models import StudentModel

# Create your views here.

def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')
        
        student = StudentModel.objects.create(name = name, age = age, course = course)
        student.save()
        print(f"{name} --- {age} ---- {course}")
        return redirect("student_list")
    return render(request, "students/add_student.html")


def student_list(request):
    students = StudentModel.objects.all()
    return render(request, "students/students_list.html", {"data": students})


def update_student(request, id):
    student = get_object_or_404(StudentModel, pk= id)
    # student = StudentModel.objects.get(pk= id)

    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')

        student.name = name
        student.age = age
        student.course = course
        student.save()

        print(f"{name} --- {age} ---- {course}")
        return redirect("student_list")
    return render(request, "students/update_student.html", {"data": student})


def delete_student(request, id):
    student = StudentModel.objects.get(pk = id).delete()
    return redirect("student_list")