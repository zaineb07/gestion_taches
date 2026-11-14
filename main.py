taches = [] 

def ajouter():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    numero = len(taches) + 1
    taches.append((numero, titre))
    print("Tâche ajoutée avec succès.")

def afficher():
    if len(taches) == 0:
        print("La liste est vide.")
        return
    for numero, titre in taches:
        print(f"{numero} - {titre}")
def rechercher():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for numero, titre in taches:
        if mot in titre.lower():
            print(f"{numero} - {titre}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher   0. Quitter")
    choix = input("Votre choix : ")
    if choix == "1":
        ajouter()
    elif choix == "2":
        afficher()
    elif choix == "0":
        print("Au revoir !")
        break
    elif choix == "3":
        rechercher()
    else:
        print("Erreur : option invalide.")
