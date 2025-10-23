from django.contrib import admin

from .models import Invites, Boisson, Message, TableInvite, Marie, Statut, Etat

@admin.register(Invites)
class InvitesAdmin(admin.ModelAdmin):
	list_display = ('Nom', 'Prenom', 'idTable', 'codeStatut', 'codeEtat')
	search_fields = ('Nom', 'Prenom',)
	
@admin.register(Boisson)
class BoissonAdmin(admin.ModelAdmin):
	list_display = ('CodeBoisson', 'Libelle', 'idInvite')

@admin.register(Statut)
class StatutAdmin(admin.ModelAdmin):
	list_display = ('codeStatut', 'libelle')

@admin.register(Etat)
class EtatAdmin(admin.ModelAdmin):
	list_display = ('codeEtat', 'libelle')

@admin.register(Marie)
class MarieAdmin(admin.ModelAdmin):
	list_display = ('codeMarie', 'Nom')

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
	list_display = ('idMessage', 'Nom', 'Message')

@admin.register(TableInvite)
class TableAdmin(admin.ModelAdmin):
	list_display = ('idTable', 'Libelle')