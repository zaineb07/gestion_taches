taches = []


def ajouter():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    print("Tâche ajoutée avec succès.")


def afficher():
    if len(taches) == 0:
        print("La liste est vide.")
        return
    for numero, t in enumerate(taches, start=1):
        etat = "Terminée" if t["terminee"] else "À faire"
        print(f"{numero} - {t['titre']} [{etat}]")


def rechercher():
    mot = input("Mot à rechercher : ").strip().lower()
    trouve = False
    for numero, t in enumerate(taches, start=1):
        if mot in t["titre"].lower():
            etat = "Terminée" if t["terminee"] else "À faire"
            print(f"{numero} - {t['titre']} [{etat}]")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")


def choisir_numero():
    """Demande un numéro et retourne l'index, ou None si invalide."""
    if len(taches) == 0:
        print("La liste est vide.")
        return None
    afficher()
    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Erreur : veuillez entrer un numéro valide.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Erreur : ce numéro n'existe pas.")
        return None
    return numero - 1


def modifier():
    index = choisir_numero()
    if index is None:
        return
    nouveau_titre = input("Nouveau titre : ").strip()
    if nouveau_titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    taches[index]["titre"] = nouveau_titre
    print("Tâche modifiée.")


def supprimer():
    index = choisir_numero()
    if index is None:
        return
    confirmation = input(f"Supprimer « {taches[index]['titre']} » ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(index)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def terminer():
    index = choisir_numero()
    if index is None:
        return
    taches[index]["terminee"] = True
    print("Tâche marquée comme terminée.")


while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter   2. Afficher   3. Rechercher")
    print("4. Modifier   5. Supprimer   6. Terminer   0. Quitter")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        ajouter()
    elif choix == "2":
        afficher()
    elif choix == "3":
        rechercher()
    elif choix == "4":
        modifier()
    elif choix == "5":
        supprimer()
    elif choix == "6":
        terminer()
    elif choix == "0":
        print("Au revoir !")
        break
    else:
        print("Erreur : option invalide.")