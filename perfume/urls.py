from django.urls import path
from perfume import views

urlpatterns = [
    path('', views.home, name='home'),
    path('perfumes/', views.showPerfumes, name='perfumes'),

    path('add/', views.addPerfume, name='add'),
    path('delete/<int:id>/', views.deletePerfume, name='delete'),
    path('update/<int:id>/', views.updatePerfume, name='update'),
]