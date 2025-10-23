from django.db import models


class Statut(models.Model):
	codeStatut = models.AutoField(primary_key=True)
	libelle = models.CharField(max_length=100)
	def __str__(self):
		return self.libelle

class Marie(models.Model):
	codeMarie = models.AutoField(primary_key=True)
	Nom = models.CharField(max_length=100)
	def __str__(self):
		return self.Nom

class Etat (models.Model):
	codeEtat = models.AutoField(primary_key=True)
	libelle = models.CharField(max_length=100)
	def __str__(self):
		return self.libelle

class Message(models.Model):
	idMessage = models.AutoField(primary_key=True)
	Nom = models.CharField(max_length=100)
	Message = models.TextField()

class TableInvite(models.Model):
	idTable = models.AutoField(primary_key=True)
	Libelle = models.CharField(max_length=255)

	def __str__(self):
		return self.Libelle

class Invites(models.Model):
	idInvite = models.AutoField(primary_key=True)
	Nom = models.CharField(max_length=100)
	Prenom = models.CharField(max_length=100)
	idTable = models.ForeignKey('TableInvite', on_delete=models.SET_NULL, null=True, blank=True)
	codeStatut = models.ForeignKey('Statut', on_delete=models.SET_NULL, null=True, blank=True)
	codeEtat = models.ForeignKey('Etat', on_delete=models.SET_NULL, null=True, blank=True)
	codeMarie = models.ForeignKey('Marie', on_delete=models.SET_NULL, null=True, blank=True)

	def __str__(self):
		return f"{self.Nom} {self.Prenom}"

class Boisson(models.Model):
	CodeBoisson = models.AutoField(primary_key=True)
	Libelle = models.CharField(max_length=100)
	idInvite = models.ForeignKey(Invites, on_delete=models.CASCADE)