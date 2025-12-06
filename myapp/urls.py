from tkinter.font import names

from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
 path('',views.fun,name='fun'),
 path("reg/",views.register,name='register'),
 path("up/<int:id>",views.update,name='update'),
 path("del/<int:id>",views.delete,name='delete')
]
