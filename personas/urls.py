from django.urls import path
from .import views

#### se creara la url que utilizara la funcion que habilitara el index
urlpatterns =[

path('',views.index,name='index'),
    
]