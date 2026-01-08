from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class AnneeScolaire(models.Model):
    nom = models.CharField(max_length=50, verbose_name="Nom de l'année", unique=True)
    date_debut = models.DateField(verbose_name="Date de début")
    date_fin = models.DateField(verbose_name="Date de fin")
    active = models.BooleanField(default=False, verbose_name="Année active")

    class Meta:
        verbose_name = "Année Scolaire"
        verbose_name_plural = "Années Scolaires"

    def __str__(self):
        return self.nom

class Classe(models.Model):
    nom = models.CharField(max_length=50, verbose_name="Nom de la classe (ex: 6ème A)", unique=True)
    niveau = models.CharField(max_length=50, verbose_name="Niveau", blank=True)

    class Meta:
        verbose_name = "Classe"
        verbose_name_plural = "Classes"

    def __str__(self):
        return self.nom

class Matiere(models.Model):
    nom = models.CharField(max_length=100, verbose_name="Nom de la matière", unique=True)
    coefficient = models.PositiveIntegerField(default=1, verbose_name="Coefficient")

    class Meta:
        verbose_name = "Matière"
        verbose_name_plural = "Matières"

    def __str__(self):
        return self.nom

class Professeur(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Compte utilisateur")
    telephone = models.CharField(max_length=20, verbose_name="Téléphone")
    matieres = models.ManyToManyField(Matiere, verbose_name="Matières enseignées")
    classes = models.ManyToManyField(Classe, verbose_name="Classes enseignées", blank=True)
    
    class Meta:
        verbose_name = "Professeur"
        verbose_name_plural = "Professeurs"

    def __str__(self):
        return self.get_full_name()

    def get_full_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

class Etudiant(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Compte utilisateur", null=True, blank=True)
    classe = models.ForeignKey(Classe, on_delete=models.SET_NULL, null=True, verbose_name="Classe/Niveau")
    date_naissance = models.DateField(verbose_name="Date de naissance")
    matricule = models.CharField(max_length=20, unique=True, verbose_name="Matricule")
    telephone_parent = models.CharField(max_length=20, verbose_name="Téléphone (Facultatif)", blank=True)
    adresse = models.TextField(verbose_name="Adresse", blank=True)

    class Meta:
        verbose_name = "Étudiant"
        verbose_name_plural = "Étudiants"

    def __str__(self):
        if self.user:
            return f"{self.get_full_name()} ({self.matricule})"
        return self.matricule

    def get_full_name(self):
        if self.user:
            return f"{self.user.first_name} {self.user.last_name}"
        return "Étudiant sans compte"

class Note(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE, verbose_name="Étudiant")
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE, verbose_name="Matière")
    professeur = models.ForeignKey(Professeur, on_delete=models.SET_NULL, null=True, verbose_name="Professeur")
    valeur = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Note", validators=[MinValueValidator(0), MaxValueValidator(20)])
    date_evaluation = models.DateField(auto_now_add=True, verbose_name="Date de l'évaluation")
    annee_scolaire = models.ForeignKey(AnneeScolaire, on_delete=models.CASCADE, verbose_name="Année Scolaire")
    type_note = models.CharField(max_length=50, verbose_name="Type de note (Devoir, Compo...)", default="Devoir")

    class Meta:
        verbose_name = "Note"
        verbose_name_plural = "Notes"
        ordering = ['-date_evaluation']

    def __str__(self):
        return f"{self.etudiant} - {self.matiere}: {self.valeur}"
