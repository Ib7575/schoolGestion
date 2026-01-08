# Guide Complet de l'Application SchoolGestion

Bienvenue dans le guide officiel de **SchoolGestion**. Ce document a pour but de vous expliquer en détail le fonctionnement, la structure et la philosophie de cette application de gestion académique.

## 🌟 Philosophie du Projet
SchoolGestion n'est pas qu'un simple outil de saisie de notes. C'est une plateforme **premium** conçue avec une esthétique moderne (Glassmorphism) et une expérience utilisateur (UX) fluide, visant à simplifier la vie académique des étudiants et des professeurs.

---

## 🏗️ Structure Technique

### 1. Architecture du Projet (Django)
Le projet est divisé en deux parties principales :
-   **`schools/`** : Le cœur de la configuration Django. C'est ici que l'on définit les réglages de sécurité, la base de données et les routes principales.
-   **`school/`** : L'application métier. Elle contient toute la logique de gestion des étudiants, des professeurs et des notes.

### 2. Les briques du code (`school/`)
-   **`models.py`** : Le plan de votre base de données.
-   **`views.py`** : Le cerveau. C'est ici que les calculs (comme les moyennes) et les vérifications de sécurité sont effectués.
-   **`forms.py`** : La porte d'entrée des données. Ces fichiers s'assurent que les informations saisies sont correctes.
-   **`templates/`** : L'interface visuelle (HTML augmenté par Tailwind CSS).

---

## 🧑‍🤝‍🧑 Qui est Qui ? (Les Rôles)

### 🎓 L'Étudiant
-   **Inscription** : L'étudiant crée son compte en renvoyant ses informations de base et son niveau (ex: Licence 1).
-   **Dashboard** : Un espace visuel affichant :
    -   Sa **moyenne générale** calculée en temps réel.
    -   Son **bulletin de notes** complet avec le nom de la matière, le type d'évaluation et le coefficient.
    -   Une barre de progression dynamique de ses performances.

### 👨‍🏫 Le Professeur
-   **Gestion des Classes** : Le professeur peut voir toutes les classes qui lui sont assignées par l'administrateur.
-   **Notation** : Pour chaque classe, il accède à la liste des étudiants et peut cliquer sur "Ajouter une note" pour ouvrir un formulaire de saisie intelligent.
-   **Matières** : Il ne peut saisir des notes que pour les matières qu'il enseigne (filtrage automatique).

### 🛠️ L'Administrateur
-   Accès total via `/admin/`.
-   Responsable de la création des **Matières**, des **Années Scolaires** et de l'assignation des professeurs aux classes.

---

## ⚙️ Structure des Données (Le Modèle)

Voici comment les informations sont reliées entre elles :

```mermaid
classDiagram
    User "1" -- "1" Etudiant : est un
    User "1" -- "1" Professeur : est un
    Classe "1" -- "n" Etudiant : contient
    Professeur "n" -- "n" Classe : enseigne à
    Professeur "n" -- "n" Matiere : enseigne
    Matiere "1" -- "n" Note : possède
    Etudiant "1" -- "n" Note : a reçu
    AnneeScolaire "1" -- "n" Note : appartient à
```

-   **Matière** : Possède un nom et un **coefficient** (important pour le calcul de la moyenne).
-   **Année Scolaire** : Une année doit être marquée comme **Active** pour que les nouvelles notes puissent être enregistrées.

---

## 🚀 Utilisation Courante

### Saisie d'une note
1. Le professeur se connecte et accède à sa classe.
2. Il sélectionne un étudiant.
3. Il remplit le formulaire :
    -   **Matière** : Choix parmi ses matières assignées.
    -   **Valeur** : De 0 à 20 (accepte les décimales comme 15.25).
    -   **Type** : Devoir, Composition, Examen, etc.
4. La note est enregistrée et l'étudiant voit sa moyenne mise à jour instantanément.

### Gestion Admin
Pour que l'application fonctionne parfaitement :
1. Créez une **Année Scolaire** et cochez "Active".
2. Créez des **Matières** avec leurs coefficients.
3. Assignez les professeurs à leurs **Classes** et **Matières** respectives via l'interface d'administration.

---

## 🎨 Design & Expérience
L'application utilise :
-   **Glassmorphism** : Pour un look moderne et épuré.
-   **Lucide Icons** : Pour une navigation intuitive.
-   **Tailwind CSS** : Pour une rapidité et une réactivité maximale sur mobile.
