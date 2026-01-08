from django.core.management.base import BaseCommand
from school.models import Classe, Matiere, AnneeScolaire
from django.contrib.auth.models import User
from datetime import date

class Command(BaseCommand):
    help = 'Initialise les données de l\'application school (Universitaire)'

    def handle(self, *args, **kwargs):
        self.stdout.write('Création des données universitaires...')

        # Année Scolaire
        annee, created = AnneeScolaire.objects.get_or_create(
            nom="2023-2024",
            defaults={
                'date_debut': date(2023, 9, 1),
                'date_fin': date(2024, 6, 30),
                'active': True
            }
        )

        # Classes (Niveaux Universitaires)
        niveaux = [
            ("Licence 1", "Licence"),
            ("Licence 2", "Licence"),
            ("Licence 3", "Licence"),
            ("Master 1", "Master"),
            ("Master 2", "Master"),
            ("Doctorat", "Doctorat")
        ]
        classes_objs = []
        for nom, niveau in niveaux:
            obj, created = Classe.objects.get_or_create(nom=nom, defaults={'niveau': niveau})
            classes_objs.append(obj)
            if created:
                self.stdout.write(f'Niveau {nom} créé.')

        # Matières (Unités d'Enseignement)
        matieres = [
            ("Algorithmique", 6),
            ("Bases de Données", 5),
            ("Systèmes d'Exploitation", 5),
            ("Réseaux", 4),
            ("Programmation Web", 4),
            ("Analyse Mathématique", 4),
            ("Anglais Technique", 2),
            ("Droit Informatique", 2)
        ]
        for nom, coef in matieres:
            obj, created = Matiere.objects.get_or_create(nom=nom, defaults={'coefficient': coef})
            if created:
                self.stdout.write(f'UE {nom} créée.')

        # Superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@school.com', 'admin')
            self.stdout.write('Superuser "admin" (mdp: "admin") créé.')

        self.stdout.write(self.style.SUCCESS('Initialisation terminée.'))
