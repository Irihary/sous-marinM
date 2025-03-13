#!/usr/bin/env python3
from time import sleep
import pyxel
import random

# JUSQU'À L'AUTOMATISATION COMPLÈTE DE L'ÉCRAN, SUPPOSONS QUE LE NÔTRE FASSE TOUJOURS 213 x 213 PYXELS

class Vaisseau:
    """Crée le vaisseau d'un joueur."""
    def __init__(self, x: int, y: int) -> None:
        """Initialise les attributs du vaisseau.
        x, abscisse du vaisseau
        y, ordonnée du vaisseau"""
        # Attributs liés au jeu
        self.score = 0
        self.ecran = (x * 2, y * 4 // 3)  # Screen playing size

        # Attributs liés aux mouvements du vaisseau
        self.coordonnees = [x, y]
        self.direction = [0, 0]
        self.vitesse = 2.69
        self.justtouched = False

        # Attributs liés à l'état du vaisseau
        self.vies = 5
        self.in_life = True

    def mouvements_normaux(self) -> None:
        """Gère les déplacements d'un vaisseau dans toutes les directions."""
        # Initialise une direction neutre à chaque frame
        self.direction = [0, 0]

        # Déplacements
        if pyxel.btn(pyxel.KEY_LEFT) and self.coordonnees[0] > 0:  # à gauche
            self.direction[0] = -1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.coordonnees[0] < self.ecran[0] - 16:  # à droite
            self.direction[0] = 1
        if pyxel.btn(pyxel.KEY_UP) and self.coordonnees[1] > 0:  # vers le haut
            self.direction[1] = -1
        if pyxel.btn(pyxel.KEY_DOWN) and self.coordonnees[1] < self.ecran[1] - 16:  # vers le bas
            self.direction[1] = 1

        # Met à jour les coordonnées en fonction de la direction et de la vitesse
        self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.vitesse * self.direction[1]

    def draw_vaisseau(self) -> None:
        """Dessine le vaisseau et ses attributs."""
        # Indique le score à l'écran
        pyxel.text(2, self.ecran[1] - 16, f"Score : {self.score}", 7)

        # Instant où le vaisseau se fait tuer
        if self.vies == 0:
            sleep(2.6)
            self.vies = -1  # Évite de répéter sleep(2.6)
            self.in_life = False
        # État du vaisseau : mort, fantôme
        if self.vies < 0:
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 24, 16, 16, 5)  # image du fantôme du vaisseau
            pyxel.text(85, 100, "GAME OVER", pyxel.COLOR_RED)
        # État du vaisseau : en vie
        else:
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 8, 16, 16, 5)  # l'image du vaisseau fonctionnel

        # Dessine les cœurs représentant les vies restantes
        for i in range(self.vies):
            pyxel.blt(i * 18, 5, 0, 32, 0, 16, 16, 0)

    def perte_vies(self) -> None:
        """Réduit le nombre de vies d'un vaisseau encore en état."""
        if self.vies > 0:
            self.vies -= 1

class File:
    """Crée des files, structures en FIFO."""
    def __init__(self) -> None:
        """Crée une file vide"""
        self.content = []

    def is_empty(self) -> bool:
        """Teste si une file est vide"""
        return len(self.content) == 0

    def enqueue(self, elt: any) -> None:
        """Ajoute un élément dans une file"""
        self.content.append(elt)

    def defile(self) -> any:
        """Défile le premier élément de la file"""
        if not self.is_empty():
            valeur = self.content[0]
            del self.content[0]
            return valeur
        else:
            raise ValueError("La pile est vide")

    def tete(self) -> any:
        """Renvoie le premier élément de la file"""
        if not self.is_empty():
            return self.content[0]
        else:
            raise ValueError("La pile est vide")

    def fin(self) -> any:
        """Renvoie le dernier élément de la file"""
        if not self.is_empty():
            return self.content[-1]
        else:
            raise ValueError("La pile est vide")

class Balles:
    """Gère les balles d'un vaisseau."""
    def __init__(self, vaisseau: Vaisseau) -> None:
        """Initialise les balles pour un vaisseau donné.
        vaisseau : Le vaisseau associé aux balles."""
        self.vaisseau = vaisseau
        # Projectiles des canons
        self.canons_externes = File()
        self.canons_doubles = File()
        # Attribut des canons
        self.vitesse = 3

    def tirer(self) -> None:
        """Ajoute de nouveaux projectiles à la file pour les canons externes et doubles."""
        if pyxel.btnp(pyxel.KEY_F):
            self.canons_externes.enqueue([self.vaisseau.coordonnees[0] - 6, self.vaisseau.coordonnees[1] - 12])
            self.canons_externes.enqueue([self.vaisseau.coordonnees[0] + 5, self.vaisseau.coordonnees[1] - 12])
        if pyxel.btnp(pyxel.KEY_Q):
            self.canons_doubles.enqueue([self.vaisseau.coordonnees[0] - 1, self.vaisseau.coordonnees[1] - 10])
            self.canons_doubles.enqueue([self.vaisseau.coordonnees[0] + 9, self.vaisseau.coordonnees[1] - 10])

    def update(self) -> None:
        """Met à jour la position de tous les projectiles dans la file pour les canons externes et doubles."""
        # Met à jour les positions des projectiles dans canons_externes
        temp_externes = File()
        while not self.canons_externes.is_empty():
            projectile = self.canons_externes.defile()
            projectile[1] = projectile[1] - self.vitesse  # Ajuste les coordonnées des projectiles en ajoutant la vitesse à l'axe des ordonnées
            if projectile[1] > 0:  # Vérifie si le projectile est toujours dans l'écran
                temp_externes.enqueue(projectile)
        self.canons_externes = temp_externes

        # Met à jour les positions des projectiles dans canons_doubles
        temp_doubles = File()
        while not self.canons_doubles.is_empty():
            projectile = self.canons_doubles.defile()
            projectile[1] -= self.vitesse  # Déplace les projectiles vers le haut
            if projectile[1] > 0:  # Vérifie si le projectile est toujours dans l'écran
                temp_doubles.enqueue(projectile)
        self.canons_doubles = temp_doubles

    def draw_munitions(self) -> None:
        """Dessine les balles pour les canons externes et doubles."""
        # Dessine les projectiles dans canons_externes
        temp_externes = File()
        while not self.canons_externes.is_empty():
            projectile = self.canons_externes.defile()
            pyxel.blt(projectile[0], projectile[1], 0, 0, 104, 16, 16, 5)  # Boules de feu
            temp_externes.enqueue(projectile)
        self.canons_externes = temp_externes

        # Dessine les projectiles dans canons_doubles
        temp_doubles = File()
        while not self.canons_doubles.is_empty():
            projectile = self.canons_doubles.defile()
            # Missiles
            pyxel.blt(projectile[0], projectile[1], 0, 8, 80, 8, 8, 5)
            pyxel.blt(projectile[0] + 3, projectile[1] + 7, 0, 56, 128, 3, 6, 5)
            pyxel.blt(projectile[0] + 2, projectile[1] + 7, 0, 56, 128, -3, 8, 5)
            temp_doubles.enqueue(projectile)
        self.canons_doubles = temp_doubles

class Alien:
    """Crée des aliens."""
    def __init__(self, x: int, y: int) -> None:
        """Initialise un alien avec des coordonnées aléatoires.
        x : Largeur de l'écran.
        y : Hauteur de l'écran."""
        # Attributs liés au jeu
        self.ecran = (x, y)

        # Attributs liés à l'état de l'alien
        self.in_life = True
        self.coeurs = 1.17
        self.touched = False

        # Attributs liés aux mouvements de l'alien
        self.direction = [0, 0]
        self.vitesse = 0.3
        self.coordonnees = [random.randint(5, x - 16), random.randint(0, y) // 3]

    def deplacements(self) -> None:
        """Déplace les aliens du haut vers le bas de l'écran et aléatoirement de gauche à droite."""
        choix = random.choice([-1, 0, 1]) * 3
        self.direction = [choix, 1]
        if 0 < (self.coordonnees[0] + self.vitesse * self.direction[0]) < self.ecran[0] - 16:  # Vérifie que l'alien se déplace dans l'écran
            self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
            self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
        else:
            self.coordonnees[0] = self.coordonnees[0] * (-1) + self.vitesse * self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.vitesse

    def draw_alien(self) -> None:
        """Dessine l'alien en fonction de son état de vie."""
        if self.coeurs > 0:
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 16, 40, 16, 16, 5)
        if self.touched:
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 16, 56, 16, 16, 5)
        if not self.in_life:
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 56, 16, 16, 5)

    def perte_vies(self) -> None:
        """Réduit le nombre de vies de l'alien."""
        self.coeurs -= 1
        if self.coeurs < 0:
            self.in_life = False

class Game_on:
    def __init__(self, l: int, h: int) -> None:
        """Initialise le jeu avec les dimensions de l'écran.
        l : Largeur de l'écran.
        h : Hauteur de l'écran."""
        self.lh = (l, h)
        self.game_state = "menu"
        self.menu_options = ["Jouer", "Aide", "Quitter"]
        self.menu_index = 0
        self.game_over_options = ["Rejouer", "Quitter"]
        self.game_over_index = 0

        self.vaisseau = Vaisseau(l // 2, h * 3 // 4)
        self.ennemis = [Alien(l, h) for _ in range(10)]
        self.balles = Balles(self.vaisseau)

        self.level = 1

        pyxel.init(l, h, title="Sous-marinM?", fps=30, quit_key=pyxel.KEY_ESCAPE)
        pyxel.load("6.pyxres")
        pyxel.run(self.update, self.draw)

    def update_ennemi(self) -> None:
        """Génère une nouvelle vague d'aliens ennemis si tous les aliens ont traversé l'écran."""
        # Vérifie si tous les aliens ont traversé l'écran
        all_crossed = all(ennemi.coordonnees[1] > pyxel.height for ennemi in self.ennemis)

        if all_crossed:
            # Augmente le niveau
            self.level += 1
            # Génère une nouvelle vague d'ennemis avec des cœurs augmentés
            self.ennemis = [Alien(self.lh[0], self.lh[1]) for _ in range(10)]
            for ennemi in self.ennemis:
                ennemi.coeurs = int(ennemi.coeurs * 1.23)
                ennemi.vitesse = ennemi.vitesse * 1.35

    def draw_fond(self) -> None:
        """Dessine le fond étoilé du jeu."""
        pyxel.cls(0)
        for _ in range(100):
            x = random.randint(0, pyxel.width - 1)
            y = random.randint(0, pyxel.height - 1)
            couleur = random.choice([7, 10, 12])
            pyxel.pset(x, y, couleur)

    def collision(self, vaisseau: Vaisseau, ennemi: Alien) -> bool:
        """Vérifie les collisions entre le vaisseau et les aliens.
        vaisseau : Le vaisseau du joueur.
        ennemi : L'alien à vérifier pour la collision."""
        if ennemi.touched and vaisseau.in_life:
            if (abs(vaisseau.coordonnees[0] - ennemi.coordonnees[0]) < 10) and (abs(vaisseau.coordonnees[1] - ennemi.coordonnees[1]) < 9):
                if pyxel.btnp(pyxel.KEY_R):
                    vaisseau.vies += 2
                    vaisseau.score += 0.5
                    ennemi.coeurs -= 1  # L'alien perd une vie
                    if ennemi.coeurs <= 0:
                        ennemi.in_life = False  # L'alien meurt
                    ennemi.touched = False
                    return True

        if not ennemi.touched and (ennemi.in_life and vaisseau.in_life):
            if (abs(vaisseau.coordonnees[0] - ennemi.coordonnees[0]) < 10) and (abs(vaisseau.coordonnees[1] - ennemi.coordonnees[1]) < 9):
                ennemi.touched = True
                vaisseau.justtouched = True
                return True

        temp_externes = File()
        while not self.balles.canons_externes.is_empty():
            projectile = self.balles.canons_externes.defile()
            if (abs(projectile[0] - ennemi.coordonnees[0]) < 10) and (abs(projectile[1] - ennemi.coordonnees[1]) < 9):
                ennemi.perte_vies()
            else:
                temp_externes.enqueue(projectile)
        self.balles.canons_externes = temp_externes

        temp_doubles = File()
        while not self.balles.canons_doubles.is_empty():
            projectile = self.balles.canons_doubles.defile()
            if (abs(projectile[0] - ennemi.coordonnees[0]) < 10) and (abs(projectile[1] - ennemi.coordonnees[1]) < 9):
                ennemi.perte_vies()
            else:
                temp_doubles.enqueue(projectile)
        self.balles.canons_doubles = temp_doubles

        return False

    def update_menu(self) -> None:
        """Met à jour l'état du menu."""
        if pyxel.btnp(pyxel.KEY_DOWN):
            self.menu_index = (self.menu_index + 1) % len(self.menu_options)
        if pyxel.btnp(pyxel.KEY_UP):
            self.menu_index = (self.menu_index - 1) % len(self.menu_options)
        if pyxel.btnp(pyxel.KEY_RETURN):
            choix = self.menu_options[self.menu_index]
            if choix != "Quitter":
                self.game_state = choix
            else:
                pyxel.quit()

    def go_back(self) -> None:
        """Retourne au menu principal."""
        if pyxel.btnp(pyxel.KEY_B):
            self.game_state = "menu"

    def update_game(self) -> None:
        """Met à jour l'état du jeu."""
        self.balles.tirer()
        self.balles.update()

        # Supprime les aliens morts de la liste
        self.ennemis = [ennemi for ennemi in self.ennemis if ennemi.in_life]

        for ennemi in self.ennemis:
            ennemi.deplacements()
            if self.collision(self.vaisseau, ennemi):
                self.vaisseau.vies -= 1
            if ennemi.coeurs == 0 and ennemi.in_life:
                self.vaisseau.score += 1
                ennemi.in_life = False

        self.vaisseau.mouvements_normaux()

        # Vérifie si tous les aliens ont traversé l'écran pour générer une nouvelle vague
        self.update_ennemi()

        if self.vaisseau.vies <= 0:
            self.game_state = "game_over"

    def update_game_over(self) -> None:
        """Met à jour l'état de game over."""
        if pyxel.btnp(pyxel.KEY_DOWN):
            self.game_over_index = (self.game_over_index + 1) % len(self.game_over_options)
        if pyxel.btnp(pyxel.KEY_UP):
            self.game_over_index = (self.game_over_index - 1) % len(self.game_over_options)
        if pyxel.btnp(pyxel.KEY_RETURN):
            choix = self.game_over_options[self.game_over_index]
            if choix == "Rejouer":
                self.reset_game()
                self.game_state = "Jouer"
            elif choix == "Quitter":
                pyxel.quit()

    def reset_game(self) -> None:
        """Réinitialise le jeu."""
        self.vaisseau = Vaisseau(self.lh[0] // 2, self.lh[1] * 3 // 4)
        self.ennemis = [Alien(self.lh[0], self.lh[1]) for _ in range(10)]
        self.balles = Balles(self.vaisseau)
        self.level = 1

    def update(self) -> None:
        """Met à jour le jeu en fonction de l'état actuel."""
        if self.game_state == "menu":
            self.update_menu()
        elif self.game_state == "Aide":
            self.go_back()
        elif self.game_state == "Jouer":
            self.update_game()
        elif self.game_state == "game_over":
            self.update_game_over()

    def draw_menu(self) -> None:
        """Dessine le menu."""
        self.draw_fond()
        pyxel.text(self.lh[0] // 6, self.lh[1] // 7 * 2, "WELCOME CAPTAIN !", 3)
        curseur = 0
        for option in self.menu_options:
            if curseur == self.menu_index:
                color = 8
            else:
                color = 7
            pyxel.text(self.lh[0] // 3, (self.lh[1] // 2) + curseur * 10, option, color)
            curseur += 1

    def draw_help(self) -> None:
        """Dessine l'aide."""
        pyxel.cls(0)
        pyxel.text(10, 10, "COMMANDES :", 5)
        pyxel.text(10, 30, "- Se deplacer / Move :", 7)
        pyxel.text(10, 40, "les fleches / the arrows", 7)
        pyxel.text(10, 50, "- Tirer / Shoot:", 7)
        pyxel.text(10, 60, "Q: Canons magiques / Magic bullets", 7)
        pyxel.text(10, 70, "F: Boules de feu / Fireballs", 7)
        pyxel.text(10, 100, "- ASTUCES :", 5)
        pyxel.text(10, 110, "Entrez en collision avec les ennemis / Crash them !", 7)
        pyxel.text(10, 80, "- Revenir au menu / Go back to menu :", 7)
        pyxel.text(10, 90, "B", 7)
        pyxel.text(10, 120, "Extract these aliens ! / Extract them !", 7)
        pyxel.text(10, 160, "- BE CAREFUL / SOYEZ PRUDENT !", 11)
        pyxel.text(10, 170, "They learn too !", 7)

    def draw_game(self) -> None:
        """Dessine l'état du jeu."""
        self.draw_fond()
        self.vaisseau.draw_vaisseau()
        for ennemi in self.ennemis:
            ennemi.draw_alien()
        self.balles.draw_munitions()

    def draw_game_over(self) -> None:
        """Dessine l'état de game over."""
        pyxel.text(self.lh[0] // 2 - 16, self.lh[1] // 2, "GAME OVER", pyxel.frame_count % 16)
        curseur = 0
        for option in self.game_over_options:
            if curseur == self.game_over_index:
                color = 8
            else:
                color = 7
            pyxel.text(self.lh[0] // 5 + 106 * curseur, self.lh[1] // 16 * 15, option, color)
            curseur += 1

    def draw(self) -> None:
        """Dessine le jeu en fonction de l'état actuel."""
        if self.game_state == "menu":
            self.draw_menu()
        elif self.game_state == "Aide":
            self.draw_help()
        elif self.game_state == "Jouer":
            self.draw_game()
        elif self.game_state == "game_over":
            self.draw_game_over()

Game_on(213, 213)
