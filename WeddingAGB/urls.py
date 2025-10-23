"""
URL configuration for WeddingAGB project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin


from django.urls import path
from WeddingAGB_App import views
from WeddingAGB_App.autocomplete import autocomplete_invite
from WeddingAGB_App.check_invite import check_invite
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accueil/', views.ma_vue2, name='index'),
    path('', views.login_invite, name='login_invite'),
    path('autocomplete-invite/', autocomplete_invite, name='autocomplete_invite'),
    path('check-invite/', check_invite, name='check_invite'),
    path('enregistrer-boisson/', views.enregistrer_boisson, name='enregistrer_boisson'),
]

# Sert les fichiers statiques en mode développement
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=None)
