
from django.urls import path
from . import views
urlpatterns = [
    path('',views.index,name='index'),
    path('add/',views.create_student,name='add'),
    path('students/',views.students,name='students'),
    path('update/<int:id>',views.update_student,name='update'),
]