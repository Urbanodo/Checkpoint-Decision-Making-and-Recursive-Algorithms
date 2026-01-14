# ===== Fonctions des exercices =====

# 1️⃣ Vérificateur d'année bissextile
def est_bissextile(annee):
    return (annee % 4 == 0 and annee % 100 != 0) or (annee % 400 == 0)

# 2️⃣ Tarification des billets
def prix_billet(age):
    if age <= 12:
        return 10
    elif 13 <= age <= 17:
        return 15
    else:
        return 20

# 3️⃣ Suite de Fibonacci (récursive)
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# 4️⃣ Vérificateur de palindrome (récursive)
import re

def est_palindrome(chaine):
    # Nettoyage : retirer espaces et ponctuation, mettre en minuscules
    chaine = re.sub(r'[^a-zA-Z0-9]', '', chaine).lower()
    
    def verifier(start, end):
        if start >= end:
            return True
        if chaine[start] != chaine[end]:
            return False
        return verifier(start + 1, end - 1)
    
    return verifier(0, len(chaine) - 1)

# ===== Menu principal =====
def menu():
    print("=== Choisissez un exercice ===")
    print("1: Vérificateur d'année bissextile")
    print("2: Tarification des billets")
    print("3: N-ième nombre de Fibonacci")
    print("4: Vérificateur de palindrome")
    
    choix = input("Entrez le numéro de l'exercice : ")
    
    if choix == "1":
        annee = int(input("Entrez l'année : "))
        print(f"{annee} est bissextile ? {'Oui' if est_bissextile(annee) else 'Non'}")
    
    elif choix == "2":
        age = int(input("Entrez votre âge : "))
        print(f"Le prix du billet est de {prix_billet(age)} $")
    
    elif choix == "3":
        n = int(input("Entrez n pour le n-ième nombre de Fibonacci : "))
        print(f"Le {n}ème nombre de Fibonacci est {fibonacci(n)}")
    
    elif choix == "4":
        chaine = input("Entrez une chaîne de caractères : ")
        print(f'"{chaine}" est palindrome ? {"Oui" if est_palindrome(chaine) else "Non"}')
    
    else:
        print("Choix invalide !")

# Lancer le menu
menu()
