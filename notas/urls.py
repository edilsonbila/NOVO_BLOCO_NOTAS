from django.urls import path
from . import views

app_name = 'notas'

urlpatterns = [
    path('', views.lista_notas, name='lista'),
    path('adicionar/', views.adicionar_nota, name='adicionar'),
    path('<int:pk>/', views.detalhe_nota, name='detalhe'),
    path('<int:pk>/editar/', views.editar_nota, name='editar'),
    path('<int:pk>/excluir/', views.excluir_nota, name='excluir'),
    path('<int:pk>/regenerar-audio/', views.regenerar_audio, name='regenerar_audio'),
]