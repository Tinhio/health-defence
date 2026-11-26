# Menu.py — menu d'accueil du jeu
import pygame
import sys
import Menu_options  # Importer le module menu_options

police = 'Font/PressStart2P-Regular.ttf'


def menu_accueil(screen, fond, sons):
    """Affiche le menu d'accueil.

    La fonction est bloquante : elle rend la main seulement quand le joueur
    clique sur JOUER ou appuie sur Entree. Avant ca, la boucle de jeu ne
    demarre pas.
    """

    police_titre = pygame.font.Font(police, 40)
    police_bouton = pygame.font.Font(police, 18)
    police_musique = pygame.font.Font(police, 12)

    # voile sombre : le fond du jeu reste visible mais le texte est lisible
    voile = pygame.Surface((900, 600), pygame.SRCALPHA)
    voile.fill((0, 0, 0, 150))

    jouer = pygame.Rect(300, 320, 280, 56)
    options = pygame.Rect(300, 390, 280, 56)
    quitter = pygame.Rect(300, 460, 280, 56)
    

    horloge = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if jouer.collidepoint(event.pos):
                    return
                if options.collidepoint(event.pos):
                    # Gérer l'événement pour les options
                    Menu_options.menu_options(screen, fond, sons)  # ecran d'options
                if quitter.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

        # --- dessin ---
        screen.blit(fond, (0, 0))
        screen.blit(voile, (0, 0))

        titre = police_titre.render("Health defence", True, (255, 220, 90))
        screen.blit(titre, titre.get_rect(center=(900 // 2, 200)))


        pygame.draw.rect(screen, (0, 0, 0), jouer.move(6, 6), border_radius=12) # ombre
        pygame.draw.rect(screen, (24, 28, 48), jouer, border_radius=12)  # fond du bouton
        pygame.draw.rect(screen, (235, 235, 245), jouer, 2, border_radius=12)  # bordure
        txt = police_bouton.render("JOUER", True, (235, 235, 245))
        screen.blit(txt, txt.get_rect(center=jouer.center))


        pygame.draw.rect(screen, (0, 0, 0), options.move(6, 6), border_radius=12)  # ombre
        pygame.draw.rect(screen, (24, 28, 48), options, border_radius=12)  # fond du bouton
        pygame.draw.rect(screen, (235, 235, 245), options, 2, border_radius=12)  # bordure
        txt = police_bouton.render("OPTIONS", True, (235, 235, 245))
        screen.blit(txt, txt.get_rect(center=options.center))


        pygame.draw.rect(screen, (0, 0, 0), quitter.move(6, 6), border_radius=12)  # ombre
        pygame.draw.rect(screen, (24, 28, 48), quitter, border_radius=12)  # fond du bouton
        pygame.draw.rect(screen, (235, 235, 245), quitter, 2, border_radius=12)  # bordure
        txt = police_bouton.render("QUITTER", True, (235, 235, 245))
        screen.blit(txt, txt.get_rect(center=quitter.center))

        pygame.display.update()
        horloge.tick(60)
