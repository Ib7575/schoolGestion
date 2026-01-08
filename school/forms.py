from django import forms
from django.contrib.auth.models import User
from .models import Etudiant, Professeur, Classe, Matiere, Note, AnneeScolaire

class TailwindFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxSelectMultiple):
                field.widget.attrs.update({'class': 'mt-1 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500'})
            elif isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded'})
            else:
                field.widget.attrs.update({
                    'class': 'mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm py-2 px-3 border border-gray-300'
                })

class UserRegistrationForm(TailwindFormMixin, forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="Mot de passe")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirmer le mot de passe")
    first_name = forms.CharField(label="Prénom", required=True)
    last_name = forms.CharField(label="Nom", required=True)
    email = forms.EmailField(label="Email", required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password']
        labels = {'username': "Nom d'utilisateur"}

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError(
                "Les mots de passe ne correspondent pas"
            )

class EtudiantRegistrationForm(TailwindFormMixin, forms.ModelForm):
    # Redéfinition sans email et sans héritage direct des champs email
    username = forms.CharField(label="Nom d'utilisateur")
    first_name = forms.CharField(label="Prénom", required=True)
    last_name = forms.CharField(label="Nom", required=True)
    password = forms.CharField(widget=forms.PasswordInput, label="Mot de passe")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirmer le mot de passe")
    
    date_naissance = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), label="Date de naissance")
    matricule = forms.CharField(label="Matricule")
    classe_nom = forms.CharField(label="Niveau/Classe (ex: Licence 1)", required=True, help_text="Entrez votre niveau (ex: L1, M2, etc.)")
    # telephone_parent et classe supprimés
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'password']

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Ce nom d'utilisateur est déjà pris.")
        return username

    def clean_matricule(self):
        matricule = self.cleaned_data['matricule']
        if Etudiant.objects.filter(matricule=matricule).exists():
            raise forms.ValidationError("Ce matricule est déjà utilisé par un autre étudiant.")
        return matricule

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError(
                "Les mots de passe ne correspondent pas"
            )

    def save(self, commit=True):
        from django.db import transaction
        with transaction.atomic():
            # Création manuelle du User pour gérer le hachage mdp
            user = User(
                username=self.cleaned_data['username'],
                first_name=self.cleaned_data['first_name'],
                last_name=self.cleaned_data['last_name']
            )
            user.set_password(self.cleaned_data["password"])
            
            # Gestion de la classe manuelle
            classe_nom = self.cleaned_data['classe_nom']
            classe_obj, created = Classe.objects.get_or_create(nom=classe_nom, defaults={'niveau': 'Universitaire'})

            if commit:
                user.save()
                Etudiant.objects.create(
                    user=user,
                    date_naissance=self.cleaned_data['date_naissance'],
                    matricule=self.cleaned_data['matricule'],
                    telephone_parent="",
                    classe=classe_obj
                )
            return user

class ProfesseurRegistrationForm(UserRegistrationForm):
    telephone = forms.CharField(label="Téléphone")
    matieres = forms.ModelMultipleChoiceField(
        queryset=Matiere.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        label="Matières enseignées",
        required=False,
        help_text="Cochez les matières que vous pouvez enseigner."
    )

    class Meta(UserRegistrationForm.Meta):
        fields = UserRegistrationForm.Meta.fields + ['telephone', 'matieres']

    def save(self, commit=True):
        from django.db import transaction
        with transaction.atomic():
            user = super().save(commit=False)
            user.set_password(self.cleaned_data["password"])
            if commit:
                user.save()
                professeur = Professeur.objects.create(
                    user=user,
                    telephone=self.cleaned_data['telephone']
                )
                if 'matieres' in self.cleaned_data:
                    professeur.matieres.set(self.cleaned_data['matieres'])
            return user
class NoteForm(TailwindFormMixin, forms.ModelForm):
    class Meta:
        model = Note
        fields = ['matiere', 'valeur', 'type_note']
        widgets = {
            'valeur': forms.NumberInput(attrs={'step': '0.25', 'min': '0', 'max': '20'}),
        }

    def __init__(self, *args, **kwargs):
        professeur = kwargs.pop('professeur', None)
        super().__init__(*args, **kwargs)
        if professeur:
            self.fields['matiere'].queryset = professeur.matieres.all()
