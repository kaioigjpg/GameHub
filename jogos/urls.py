from django.urls import path
from . import views

urlpatterns = [
    path('', views.pagina_inicial, name='inicio'),
    path('itens/', views.lista_cria_jogos, name='lista_cria_jogos'),
    path('itens/<int:id>/', views.detalhe_jogo, name='detalhe_jogo'),
]