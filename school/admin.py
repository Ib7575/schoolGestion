from django.contrib import admin
from .models import AnneeScolaire, Classe, Matiere, Professeur, Etudiant, Note

@admin.register(AnneeScolaire)
class AnneeScolaireAdmin(admin.ModelAdmin):
    list_display = ('nom', 'date_debut', 'date_fin', 'active')
    list_filter = ('active',)

@admin.register(Classe)
class ClasseAdmin(admin.ModelAdmin):
    list_display = ('nom', 'niveau')

@admin.register(Matiere)
class MatiereAdmin(admin.ModelAdmin):
    list_display = ('nom', 'coefficient')

@admin.register(Professeur)
class ProfesseurAdmin(admin.ModelAdmin):
    list_display = ('user', 'telephone')
    filter_horizontal = ('matieres', 'classes') # Pour faciliter la sélection multiple

@admin.register(Etudiant)
class EtudiantAdmin(admin.ModelAdmin):
    list_display = ('matricule', 'get_full_name', 'classe', 'date_naissance')
    list_filter = ('classe',)
    search_fields = ('matricule', 'user__last_name')

    def get_full_name(self, obj):
        if obj.user:
            return f"{obj.user.first_name} {obj.user.last_name}"
        return "Non lié"
    get_full_name.short_description = 'Nom complet'

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'matiere', 'valeur', 'date_evaluation', 'annee_scolaire')
    list_filter = ('matiere', 'annee_scolaire', 'type_note')
    search_fields = ('etudiant__user__first_name', 'etudiant__user__last_name', 'etudiant__matricule')
