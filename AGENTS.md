# Règles du projet

Projet NSI (Terminale) : jeu de tower defense en pygame (fenêtre 900x600).
Fichiers de code : `Jeu.py`, `Classe.py`, `Menu.py`.

## Règle principale : ne rien écrire sans autorisation

- L'utilisateur pose souvent des **QUESTIONS** (« on peut… ? », « comment… ? »,
  « pourquoi… ? »). Une question se répond par une explication et, si besoin,
  par du code montré **dans la réponse** : jamais en écrivant dans un fichier.
- **INTERDIT** de créer, modifier ou supprimer un fichier tant que l'utilisateur
  n'a pas écrit explicitement « modifie », « ajoute », « corrige », « crée »,
  « supprime » ou « fais-le ».
- **INTERDIT** de lancer une commande qui écrit dans le dossier (génération
  d'images ou de sons, script qui complète un fichier, `rm`, `attrib -R`)
  sans autorisation explicite.
- En cas de doute sur l'intention : expliquer d'abord, proposer la modification,
  attendre l'accord. Ne pas « rendre service » en modifiant spontanément.

## Si un fichier est en lecture seule (attrib +R)

Une erreur « Permission denied » signifie que l'utilisateur a verrouillé le
fichier volontairement. Ne pas contourner : le signaler, proposer la
modification, et attendre qu'il déverrouille lui-même avec :

    attrib -R Jeu.py Classe.py Menu.py

## Style de réponse

- Répondre en **français**, simplement, en expliquant le code ligne par ligne
  quand c'est demandé.
- S'adapter au code existant (mêmes noms, mêmes commentaires, même logique)
  plutôt que le réécrire ou le refactoriser.
- Vérifier par `py -3 -m py_compile` et signaler honnêtement ce qui n'a pas été
  testé (par exemple un rendu visuel non observé).
