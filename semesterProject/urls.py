from django.contrib import admin
from django.urls import path
from perfume import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # PAGES
    path('', views.home, name='home'),
    path('perfumes/', views.showPerfumes, name='perfumes'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    # CRUD (we will use these next)
    path('add/', views.addPerfume, name='add'),
    path('update/<int:id>/', views.updatePerfume, name='update'),
    path('delete/<int:id>/', views.deletePerfume, name='delete'),
]

# MEDIA FILES (images)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)