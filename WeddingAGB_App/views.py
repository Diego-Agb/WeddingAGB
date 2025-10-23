from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .models import Invites, Boisson
import json
@csrf_exempt
def enregistrer_boisson(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            idinvite = data.get('idinvite')
            boisson = data.get('boisson')
            if not idinvite or not boisson:
                return JsonResponse({'success': False, 'error': 'Champs manquants.'})
            # Recherche l'invité
            try:
                invite = Invites.objects.get(pk=idinvite)
            except Invites.DoesNotExist:
                return JsonResponse({'success': False, 'error': "Invité introuvable."})
            # Enregistre la boisson
            Boisson.objects.create(Libelle=boisson, idInvite=invite)
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Méthode non autorisée.'})

from django.shortcuts import render, redirect
from .models import Message

# Create your views here.
def login_invite(request):
    return render(request, 'login.html')
def ma_vue2(request):
    return render(request, 'index.html')
def ma_vue(request):
    # Redirige toujours vers la page de login
    return redirect('login_invite')