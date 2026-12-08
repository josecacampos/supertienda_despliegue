from django.urls import path
from personas import views

urlpatterns =[

path('comentar',views.comentario1,name='comentarios'),
    
]