from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('inscription/etudiant/', views.register_etudiant, name='register_etudiant'),
    path('inscription/professeur/', views.register_professeur, name='register_professeur'),
    path('connexion/', auth_views.LoginView.as_view(template_name='school/login.html'), name='login'),
    path('deconnexion/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('tableau-de-bord/', views.dashboard, name='dashboard'),
    
    # Routes Professeur
    path('classe/<int:classe_id>/', views.manage_classe, name='manage_classe'),
    path('note/<int:etudiant_id>/', views.saisie_note, name='saisie_note'),
]
