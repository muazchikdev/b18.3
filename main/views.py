from django.shortcuts import render , redirect
from main.models import Student,Group,Teacher

# Create your views here.



def main(reguest):
    students_list = Student.objects.all()
    return render(reguest, 'main/base.html', {
        "students_list": students_list
    })


def about(request):
    return render(request, "about.html")

def base(request):
    return render(request, "base.html")

def create_detall(request, id):
    group = Group.objects.get(id=id)
    return render(request, "")