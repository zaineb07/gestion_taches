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
    else:
        print("Erreur : option invalide.")