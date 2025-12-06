from  django.http import HttpResponse

from django.shortcuts import render, redirect
from django.template.context_processors import request

from .forms import employeeform
from .models import employee

# Create your views here.
def fun(request):
    obj=employee.objects.all()
    return render(request,"index.html",{'data':obj})

def register(request):
    if request.method=="POST":
        data=employeeform(request.POST)
        if data.is_valid():
            data.save()
            return redirect("/")
    myform=employeeform
    return render(request,"register.html",{'form':myform})


def update(request,id):
    obj= employee.objects.get(id=id)
    if request.method=="POST":
        form = employeeform(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect("fun")
        return redirect("update")
    myform=employeeform()
    return render(request,"update.html",{'form':myform})

def delete(request,id):
    obj=employee.objects.get(id=id)
    if request.method=="POST":
        obj.delete()
        return redirect("fun")
    return render(request,"delete.html")
