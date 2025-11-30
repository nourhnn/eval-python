from abc import ABC, abstractmethod
import random
import time

# Couleurs pour le terminal
ROUGE = "\033[91m"
VERT = "\033[92m"
BLEU = "\033[94m"
JAUNE = "\033[93m"
GRIS = "\033[90m"
RESET = "\033[0m"


class Personnage(ABC):
    def __init__(self, nom, frappes):
        # propriétés privées
        self.__nom = nom
        self.__vie = 100
        self.__frappes = frappes
        self.__experience = 0
        self.__degats = 0

        # tour reste public
        self.tour = None

    # --- propriétés ---

    @property
    def nom(self):
        return self.__nom

    @nom.setter
    def nom(self, valeur):
        if not isinstance(valeur, str) or not valeur.strip():
            raise ValueError("Le nom doit être une chaîne non vide.")
        self.__nom = valeur

    @property
    def vie(self):
        return self.__vie

    @vie.setter
    def vie(self, valeur):
        if not isinstance(valeur, (int, float)) or valeur < 0:
            raise ValueError("La vie doit être un nombre positif ou nulle.")
        self.__vie = valeur

    @property
    def frappes(self):
        return self.__frappes

    @frappes.setter
    def frappes(self, valeur):
        if not isinstance(valeur, list) or len(valeur) == 0:
            raise ValueError("Les frappes doivent être une liste non vide.")
        self.__frappes = valeur

    @property
    def experience(self):
        return self.__experience

    @experience.setter
    def experience(self, valeur):
        if not isinstance(valeur, (int, float)) or valeur < 0:
            raise ValueError("L'expérience doit être un nombre positif ou nulle.")
        self.__experience = valeur

    @property
    def degats(self):
        return self.__degats

    @degats.setter
    def degats(self, valeur):
        if not isinstance(valeur, (int, float)) or valeur < 0:
            raise ValueError("Les dégâts doivent être un nombre positif ou nulle.")
        self.__degats = valeur

    # --- actions ---

    def esquive(self):
        # 30% de chances d'esquiver
        return random.random() < 0.3

    def frappe(self, cible, frappe_choisie):
        """
        frappe_choisie est un dict :
        {"nom": str, "force": nombre, "xp": nombre}
        """
        nom_frappe = frappe_choisie["nom"]
        force = frappe_choisie["force"]
        xp_gain = frappe_choisie["xp"]

        print(
            f"{BLEU}{self.nom}{RESET} lance "
            f"{JAUNE}{nom_frappe} ⚔️{RESET} sur {ROUGE}{cible.nom}{RESET}"
        )

        if cible.esquive():
            print(f"{VERT}{cible.nom} esquive l'attaque ✨{RESET}")
            return

        # xp pour l'attaquant si ça touche
        self.experience += xp_gain

        # la cible prend les dégâts
        cible.recoit_degats(adversaire=self, force_frappe=force)

    def recoit_degats(self, adversaire, force_frappe):
        # dégâts = force + expérience de l'adversaire
        total_degats = force_frappe + adversaire.experience
        self.degats += total_degats
        # on baisse aussi la vie pour suivre visuellement
        self.vie = max(0, self.vie - total_degats)

        print(
            f"{ROUGE}{self.nom} reçoit {total_degats:.1f} dégâts "
            f"(vie restante: {self.vie:.1f}, xp: {self.experience:.1f}, "
            f"dégâts cumulés: {self.degats:.1f}){RESET}"
        )

    @abstractmethod
    def choisir_frappe(self):
        # chaque perso gère son choix de frappe
        pass


class MagicienBlanc(Personnage):
    def __init__(self):
        frappes = [
            {"nom": "Lumière sacrée", "force": 12, "xp": 4},
            {"nom": "Rayon purificateur", "force": 18, "xp": 6},
        ]
        super().__init__("Magicien Blanc", frappes)
        self.tour = "joueur1"

    def choisir_frappe(self):
        return random.choice(self.frappes)


class RoiSorcier(Personnage):
    def __init__(self):
        frappes = [
            {"nom": "Lame maudite", "force": 10, "xp": 3},
            {"nom": "Ombre mortelle", "force": 20, "xp": 7},
        ]
        super().__init__("Roi Sorcier", frappes)
        self.tour = "joueur2"

    def choisir_frappe(self):
        return random.choice(self.frappes)


def afficher_etat(personnage):
    print(
        f"{GRIS}→ {personnage.nom} | vie: {personnage.vie:.1f} | "
        f"xp: {personnage.experience:.1f} | dégâts: {personnage.degats:.1f}{RESET}"
    )


def combat():
    joueur1 = MagicienBlanc()
    joueur2 = RoiSorcier()

    print(f"{JAUNE}✨ Début du combat entre {joueur1.nom} et {joueur2.nom} ✨{RESET}\n")

    tour = 1
    # fin quand les dégâts d'un des deux dépassent sa vie
    while joueur1.degats <= joueur1.vie and joueur2.degats <= joueur2.vie:
        print(f"{GRIS}----- Tour {tour} -----{RESET}")

        # tour du magicien blanc
        frappe = joueur1.choisir_frappe()
        joueur1.frappe(joueur2, frappe)

        if joueur2.degats > joueur2.vie:
            break

        # tour du roi sorcier
        frappe = joueur2.choisir_frappe()
        joueur2.frappe(joueur1, frappe)

        afficher_etat(joueur1)
        afficher_etat(joueur2)

        tour += 1
        time.sleep(1)

    print()
    if joueur1.degats <= joueur1.vie:
        print(f"{VERT}{joueur1.nom} l'emporte !{RESET}")
    else:
        print(f"{ROUGE}{joueur2.nom} gagne le combat !{RESET}")


if __name__ == "__main__":
    combat()
