from django.urls import path
from .urls import views

urlpatterns = [
    path('list_produits/', views.afficher_produits),
     path('search_product/',views.rechercher_produits, name="listing"),
]