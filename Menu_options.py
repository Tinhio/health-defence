# Menu_options.py — ecran d'options du jeu
import pygame
import sys

police = 'Font/PressStart2P-Regular.ttf'
def menu_options(screen, fond, sons):
    """Affiche l'ecran d'options.

    Fonction bloquante : rend la main au clic sur RETOUR ou sur Echap.
    'sons' est la liste des bruitages du jeu, passee par Jeu.py : on lit leur
    volume pour savoir s'ils sont actifs, et on le modifie pour les couper.
    """

    police_titre = pygame.font.Font(police, 32)
    police_bouton = pygame.font.Font(police, 14)

    # voile sombre : le fond du jeu reste visible mais le texte est lisible
    voile = pygame.Surface((900, 600), pygame.SRCALPHA)
    voile.fill((0, 0, 0, 190))

    son = pygame.Rect(310, 230, 280, 56)
    musique = pygame.Rect(310, 300, 280, 56)
    moins = pygame.Rect(310, 380, 56, 56)
    plus = pygame.Rect(534, 380, 56, 56)
    retour = pygame.Rect(310, 470, 280, 56)
    
    horloge = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return  # Echap = retour
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if retour.collidepoint(event.pos):
                    return
                if son.collidepoint(event.pos):
                    if sons[0].get_volume() > 0 : # son actif : on coupe
                        for s in sons :
                            s.set_volume(0)
                    else : # son coupe : on remet
                        for s in sons :
                            s.set_volume(1)
                if musique.collidepoint(event.pos):
                    if pygame.mixer.music.get_volume() > 0:
                        pygame.mixer.music.set_volume(0)
                    else:
                        pygame.mixer.music.set_volume(1)
                if moins.collidepoint(event.pos):
                    for s in sons :
                        s.set_volume(max(0, round(s.get_volume() - 0.1, 1))) # -10 %
                if plus.collidepoint(event.pos):
                    for s in sons :
                        s.set_volume(min(1, round(s.get_volume() + 0.1, 1))) # +10 %

        # --- dessin ---
        screen.blit(fond, (0, 0))
        screen.blit(voile, (0, 0))

        titre = police_titre.render("Options", True, (255, 220, 90))
        screen.blit(titre, titre.get_rect(center=(900 // 2, 160)))

        if sons[0].get_volume() > 0 : # son actif
            texte = "SON : ON"
        else : # son coupe
            texte = "SON : OFF"
        pygame.draw.rect(screen, (0, 0, 0), son.move(6, 6), border_radius=12)  # ombre
        pygame.draw.rect(screen, (24, 28, 48), son, border_radius=12)  # fond du bouton
        pygame.draw.rect(screen, (235, 235, 245), son, 2, border_radius=12)  # bordure
        txt = police_bouton.render(texte, True, (235, 235, 245))
        screen.blit(txt, txt.get_rect(center=son.center))

        if pygame.mixer.music.get_volume() > 0 : # musique active
            texte = "MUSIQUE : ON"
        else : # musique coupee
            texte = "MUSIQUE : OFF"
        pygame.draw.rect(screen, (0, 0, 0), musique.move(6, 6), border_radius=12)  # ombre
        pygame.draw.rect(screen, (24, 28, 48), musique, border_radius=12)  # fond du bouton
        pygame.draw.rect(screen, (235, 235, 245), musique, 2, border_radius=12)  # bordure
        txt = police_bouton.render(texte, True, (235, 235, 245))
        screen.blit(txt, txt.get_rect(center=musique.center))

        # volume actuel, entre les deux boutons
        texte = str(int(round(sons[0].get_volume(), 1) * 100)) + "%"
        txt = police_bouton.render(texte, True, (255, 220, 90))
        screen.blit(txt, txt.get_rect(center=(900 // 2, 408)))

        pygame.draw.rect(screen, (0, 0, 0), moins.move(6, 6), border_radius=12)  # ombre
        pygame.draw.rect(screen, (24, 28, 48), moins, border_radius=12)  # fond du bouton
        pygame.draw.rect(screen, (235, 235, 245), moins, 2, border_radius=12)  # bordure
        txt = police_bouton.render("-", True, (235, 235, 245))
        screen.blit(txt, txt.get_rect(center=moins.center))

        pygame.draw.rect(screen, (0, 0, 0), plus.move(6, 6), border_radius=12)  # ombre
        pygame.draw.rect(screen, (24, 28, 48), plus, border_radius=12)  # fond du bouton
        pygame.draw.rect(screen, (235, 235, 245), plus, 2, border_radius=12)  # bordure
        txt = police_bouton.render("+", True, (235, 235, 245))
        screen.blit(txt, txt.get_rect(center=plus.center))

        pygame.draw.rect(screen, (0, 0, 0), retour.move(6, 6), border_radius=12)  # ombre
        pygame.draw.rect(screen, (24, 28, 48), retour, border_radius=12)  # fond du bouton
        pygame.draw.rect(screen, (235, 235, 245), retour, 2, border_radius=12)  # bordure
        txt = police_bouton.render("RETOUR", True, (235, 235, 245))
        screen.blit(txt, txt.get_rect(center=retour.center))

        pygame.display.update()
        horloge.tick(60)
