import json
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
# Importez Statut pour pouvoir y accéder si nécessaire
from .models import Invites, Statut # <--- AJOUTEZ Statut

@csrf_exempt
def check_invite(request):
    """
    Vérifie si le nom/prénom saisi correspond à un invité dans la base.
    Utilise la traversée de relation (codeStatut__libelle) pour le filtre.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            nom_complet = data.get('nom', '').strip()
            
            if not nom_complet:
                return JsonResponse({'found': False})
            
            parts = nom_complet.split()
            
            # --- Recherche couple : nom seul ---
            if len(parts) == 1:
                nom = parts[0]
                # CORRECTION 1 : Traverser la relation codeStatut__libelle
                invite = Invites.objects.filter(Nom__iexact=nom, codeStatut__libelle__iexact='').first()
                
                if invite:
                    return JsonResponse({
                        'found': True, 
                        'nom': invite.Nom,
                        'idinvite': invite.idInvite, 
                        # CORRECTION 2 : Accéder au libellé du statut
                        'statut': invite.codeStatut.libelle
                    })
            
            # --- Recherche classique : nom + prénom (tolérant à l'ordre) ---
            if len(parts) >= 2:
                # Tentative 1 : Nom = premier, Prenom = reste
                nom, prenom = parts[0], ' '.join(parts[1:])
                invite = Invites.objects.filter(Nom__iexact=nom, Prenom__iexact=prenom).first()
                
                if invite:
                    return JsonResponse({
                        'found': True, 
                        'nom': f"{invite.Nom} {invite.Prenom}",
                        'idinvite': invite.idInvite, 
                        # CORRECTION 2 : Accéder au libellé du statut
                        'statut': invite.codeStatut.libelle
                    })
                
                # Tentative 2 : Essayer l'inverse (prénom = premier, nom = reste)
                nom_inverse, prenom_inverse = ' '.join(parts[1:]), parts[0]
                invite = Invites.objects.filter(Nom__iexact=nom_inverse, Prenom__iexact=prenom_inverse).first()
                
                if invite:
                    return JsonResponse({
                        'found': True, 
                        'nom': f"{invite.Nom} {invite.Prenom}",
                        'idinvite': invite.idInvite, 
                        # CORRECTION 2 : Accéder au libellé du statut
                        'statut': invite.codeStatut.libelle
                    })

            return JsonResponse({'found': False})
            
        except Exception as e:
            # Vous pourriez imprimer 'e' ou le logger pour diagnostiquer les erreurs inattendues
            return JsonResponse({'found': False})
            
    return JsonResponse({'found': False})