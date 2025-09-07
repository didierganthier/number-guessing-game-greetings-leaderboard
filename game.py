from random import randint
from datetime import datetime

# Global leaderboard list to store scores
leaderboard = []

def get_time_greeting():
    """Return a greeting based on the time of day."""
    return "Bonjour" if datetime.now().hour < 18 else "Bonsoir"

def salutation(name, sexe):
    """Return a personalized greeting based on name, gender, and time of day."""
    greeting = get_time_greeting()
    title = "Monsieur" if sexe.lower() == "homme" else "Madame"
    return f"{greeting} {title} {name}"

def calculate_score(difficulty, attempts, max_attempts):
    """Calculate score based on difficulty and attempts used."""
    # Base scores: easy=1000, medium=2000, hard=3000
    base_scores = {"facile": 1000, "moyen": 2000, "difficile": 3000}
    # Score = base_score * (1 - attempts/max_attempts)
    return int(base_scores[difficulty] * (1 - attempts / max_attempts))

def play_guess_game(name, sexe, difficulty):
    settings = {
        "facile": {"min": 1, "max": 50, "attempts": 10},
        "moyen": {"min": 1, "max": 100, "attempts": 7},
        "difficile": {"min": 1, "max": 200, "attempts": 5}
    }

    min_num = settings[difficulty]["min"]
    max_num = settings[difficulty]["max"]
    max_attempts = settings[difficulty]["attempts"]

    target = randint(min_num, max_num)
    attempts = 0

    print(f"\n{salutation(name, sexe)}, bienvenue au jeu de devinettes !")
    print(f"Niveau : ${difficulty}")
    print(f"Devinez un nombre entre {min_num} et {max_num}. Vous avez {max_attempts} essais")

    while attempts < max_attempts:
        try:
            guess = int(input("Entrez votre devinette: "))
            attempts += 1
            
            if guess < min_num or guess > max_num:
                print(f"Veuillez entrer un nombre entre {min_num} et {max_num}")
                continue
            
            if guess == target:
                score = calculate_score(difficulty, attempts, max_attempts)
                print(f"Félicitations ! Vous avez deviné en {attempts} essais ! Score : {score}")
                leaderboard.append({"name": name, "difficulty": difficulty, "attempts": attempts, "score": score})
                return True
            elif guess < target:
                print("Trop bas ! Essayez un nombre plus grand.")
                print(f"Essais restants : {max_attempts - attempts}")
            else:
                print("Trop haut ! Essayez un nombre plus petit.")
                print(f"Essais restants : {max_attempts - attempts}")
        except ValueError:
            print("Veuillez entrer un nombre valide")

    print(f"Jeu terminé! Le nombre était {target}. Vous avez épuisé vos essais,")
    return False

def main():
    while True:
        name = input("Entrez votre nom (ou quitter pour arrêter) : ").strip()
        if name.lower() == "quitter":
            print("Au revoir")
            break
        if not name:
            print("Veuillez entrer un nom valide")
            continue

        sexe = input("Homme ou Femme? (h/f)").lower()
        if sexe not in ["h", "f"]:
            print("Entrez h ou f")
            continue
        
        difficulty = input("Choisissez une difficulté: (facile / moyen / difficile)")
        if difficulty not in ["facile", "moyen", "difficile"]:
            print("Choisissez une difficulté")
            continue

        play_guess_game(name, sexe, difficulty)
    
if __name__ == "__main__":
    main()