# Application de Gestion de Produits (Django)

Cette application web permet de gérer un inventaire de produits classés par catégories. Elle a été développée avec Django et stylisée avec un design personnalisé Mauve & Rose utilisant Bootstrap 5.

## Fonctionnalités
- **CRUD Catégories** : Ajouter, lister, modifier et supprimer des catégories.
- **CRUD Produits** : Ajouter, lister (avec tri par ID décroissant), modifier et supprimer des produits.
- **Tableau de Bord** : Page d'accueil avec les statistiques globales du projet.
- **Interface Admin** : Accès complet aux données via `/admin/`.


## Installation

1. **Extraire le dossier** du projet.
2. **Créer un environnement virtuel** (recommandé) :
   ```bash
   python -m venv venv
   venv\Scripts\activate    
   ```
3. **Installer les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

## Exécution

1. **Appliquer les migrations** (pour créer la base de données locale) :
   ```bash
   python manage.py migrate
   ```
2. **Créer un compte administrateur** :
   ```bash
   python manage.py createsuperuser
   ```
3. **Lancer le serveur de développement** :
   ```bash
   python manage.py runserver
   ```
4. **Accéder à l'application** :
   - Application : [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - Administration : [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Structure du Projet
- `AppGestion/` : Configuration globale du projet Django.
- `gestion/` : Application principale (modèles, vues, formulaires, templates).
- `db.sqlite3` : Base de données locale.
- `manage.py` : Utilitaire de ligne de commande Django.
