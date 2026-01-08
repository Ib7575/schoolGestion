from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import EtudiantRegistrationForm, ProfesseurRegistrationForm
from .models import Etudiant, Professeur, Note, Classe, Matiere, AnneeScolaire

def home(request):
    return render(request, 'school/home.html')

def register_etudiant(request):
    if request.method == 'POST':
        form = EtudiantRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = EtudiantRegistrationForm()
    return render(request, 'school/register_etudiant.html', {'form': form, 'user_type': 'Étudiant'})

def register_professeur(request):
    if request.method == 'POST':
        form = ProfesseurRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = ProfesseurRegistrationForm()
    return render(request, 'school/register_professeur.html', {'form': form, 'user_type': 'Professeur'})

@login_required
def dashboard(request):
    user = request.user
    context = {}
    
    if hasattr(user, 'etudiant'):
        etudiant = user.etudiant
        context['user_role'] = 'Étudiant'
        context['etudiant'] = etudiant
        notes = Note.objects.filter(etudiant=etudiant)
        context['notes'] = notes
        
        # Calcul de la moyenne
        if notes.exists():
            total_points = sum(note.valeur * note.matiere.coefficient for note in notes)
            total_coeffs = sum(note.matiere.coefficient for note in notes)
            moyenne = total_points / total_coeffs if total_coeffs > 0 else 0
            context['moyenne'] = moyenne
            context['moyenne_pourcent'] = moyenne * 5
            
    elif hasattr(user, 'professeur'):
        professeur = user.professeur
        context['user_role'] = 'Professeur'
        context['professeur'] = professeur
        context['classes'] = professeur.classes.all()
    else:
        context['user_role'] = 'Administrateur'
    
    context['unique_debug_name'] = user.first_name if user.first_name else user.username
    return render(request, 'school/dashboard.html', context)

@login_required
def manage_classe(request, classe_id):
    user = request.user
    if not hasattr(user, 'professeur'):
        return redirect('dashboard')
    
    classe = get_object_or_404(Classe, id=classe_id)
    if not user.professeur.classes.filter(id=classe_id).exists():
        from django.contrib import messages
        messages.error(request, "Vous n'avez pas accès à cette classe.")
        return redirect('dashboard')

    etudiants = Etudiant.objects.filter(classe=classe)
    return render(request, 'school/manage_classe.html', {'classe': classe, 'etudiants': etudiants})

@login_required
def saisie_note(request, etudiant_id):
    user = request.user
    if not hasattr(user, 'professeur'):
        return redirect('dashboard')
        
    etudiant = get_object_or_404(Etudiant, id=etudiant_id)
    professeur = user.professeur
    
    # Sécurité : vérifier que l'étudiant est dans une classe du prof
    if not professeur.classes.filter(id=etudiant.classe.id).exists():
        from django.contrib import messages
        messages.error(request, "Vous n'avez pas la permission de noter cet étudiant.")
        return redirect('dashboard')

    if request.method == 'POST':
        from .forms import NoteForm
        from django.contrib import messages
        
        form = NoteForm(request.POST, professeur=professeur)
        if form.is_valid():
            note = form.save(commit=False)
            note.etudiant = etudiant
            note.professeur = professeur
            
            annee = AnneeScolaire.objects.filter(active=True).first()
            if not annee:
                messages.error(request, "Aucune année scolaire active configurée. Contactez l'administrateur.")
                return redirect('manage_classe', classe_id=etudiant.classe.id)
                
            note.annee_scolaire = annee
            note.save()
            messages.success(request, f"Note de {note.valeur} enregistrée pour {etudiant.get_full_name()}.")
            return redirect('manage_classe', classe_id=etudiant.classe.id)
    else:
        from .forms import NoteForm
        form = NoteForm(professeur=professeur)

    return render(request, 'school/saisie_note.html', {
        'etudiant': etudiant, 
        'form': form,
        'classe': etudiant.classe
    })
