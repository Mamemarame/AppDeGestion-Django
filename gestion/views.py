from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Categorie, Produit
from .forms import CategorieForm, ProduitForm

# --- Accueil ---

def home(request):
    total_produits = Produit.objects.count()
    total_categories = Categorie.objects.count()
    return render(request, 'gestion/home.html', {
        'total_produits': total_produits,
        'total_categories': total_categories
    })

# --- Vues pour les Catégories ---

def liste_categories(request):
    categories = Categorie.objects.all()
    return render(request, 'gestion/categories.html', {'categories': categories})

def ajouter_categorie(request):
    if request.method == 'POST':
        form = CategorieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Catégorie ajoutée avec succès !")
            return redirect('liste_categories')
    else:
        form = CategorieForm()
    return render(request, 'gestion/form_categorie.html', {'form': form, 'titre': "Ajouter une catégorie"})

def modifier_categorie(request, id):
    categorie = get_object_or_404(Categorie, id=id)
    if request.method == 'POST':
        form = CategorieForm(request.POST, instance=categorie)
        if form.is_valid():
            form.save()
            messages.success(request, "Catégorie modifiée avec succès !")
            return redirect('liste_categories')
    else:
        form = CategorieForm(instance=categorie)
    return render(request, 'gestion/form_categorie.html', {'form': form, 'titre': "Modifier la catégorie"})

def supprimer_categorie(request, id):
    categorie = get_object_or_404(Categorie, id=id)
    if request.method == 'POST':
        categorie.delete()
        messages.success(request, "Catégorie supprimée avec succès !")
        return redirect('liste_categories')
    return render(request, 'gestion/confirmer_suppression.html', {'objet': categorie, 'type': "catégorie"})

# --- Vues pour les Produits ---

def liste_produits(request):
    produits_list = Produit.objects.all().order_by('-id')
    paginator = Paginator(produits_list, 5) # 5 produits par page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'gestion/produits.html', {'page_obj': page_obj})

def ajouter_produit(request):
    if request.method == 'POST':
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Produit ajouté avec succès !")
            return redirect('liste_produits')
    else:
        form = ProduitForm()
    return render(request, 'gestion/form_produit.html', {'form': form, 'titre': "Ajouter un produit"})

def modifier_produit(request, id):
    produit = get_object_or_404(Produit, id=id)
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            messages.success(request, "Produit modifié avec succès !")
            return redirect('liste_produits')
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'gestion/form_produit.html', {'form': form, 'titre': "Modifier le produit"})

def supprimer_produit(request, id):
    produit = get_object_or_404(Produit, id=id)
    if request.method == 'POST':
        produit.delete()
        messages.success(request, "Produit supprimé avec succès !")
        return redirect('liste_produits')
    return render(request, 'gestion/confirmer_suppression.html', {'objet': produit, 'type': "produit"})
