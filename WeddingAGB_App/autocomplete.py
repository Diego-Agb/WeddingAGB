from django.http import JsonResponse
from django.db.models import Q
# Nous importons Statut car nous en avons besoin pour la traversée
from .models import Invites, Statut 

def autocomplete_invite(request):
    """
    Vue AJAX pour l'autocomplétion des noms/prénoms d'invités.
    Retourne une liste de suggestions qui commencent par la saisie utilisateur.
    """
    term = request.GET.get('term', '').strip()
    results = []
    
    if term:
        # Optimisation : L'autocomplétion devrait utiliser '__istartswith' (commence par)
        # '__icontains' (contient) est très lent sur de grandes bases de données.
        
        # Filtre les invités dont le Nom OU le Prénom commence par la saisie (insensible à la casse)
        invites = Invites.objects.filter(
            Q(Nom__istartswith=term) | Q(Prenom__istartswith=term)
        ).select_related('codeStatut') # OPTIMISATION : Pré-charge le statut en une seule requête

        for invite in invites:
            # CORRECTION : Accéder au libellé du statut via la clé étrangère
            statut_libelle = invite.codeStatut.libelle if invite.codeStatut else ''
            
            if statut_libelle and statut_libelle.strip().lower() == '':
                # Pour les couples, n'affiche que le nom de famille
                results.append(invite.Nom)
            else:
                # Pour les autres, affiche Nom Prénom
                results.append(f"{invite.Nom} {invite.Prenom}")
                
            # Évite les doublons si le Nom et le Prénom sont les mêmes (peu probable mais possible)
            # Et gère les cas où un couple a le même Nom qu'un invité simple.
            results = list(set(results))
            
    # La fonction JsonResponse() accepte une liste, mais 'safe=False' est nécessaire si ce n'est pas un dictionnaire.
    return JsonResponse(results, safe=False)