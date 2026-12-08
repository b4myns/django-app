from django.urls import path

from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='list'),
    path('list_produits/', views.product_list, name='product_list'),
    path('search_product/', views.rechercher_produits, name='search'),
    path('commander/',views.commander_prd, name="commander"),
    
    path('commandes/',views.afficher_cmd, name="CmdList"),
    path('commandes/edit/<int:pk>/', views.edit_cmd, name='CmdEdit'),
 ]

