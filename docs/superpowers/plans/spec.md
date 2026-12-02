# Spec

Le programme intègre vision, geste et voix dans un pilotage arbitré du robot,
avec Nav2 comme dorsale finale. Chaque modalité produit des commandes ;
l'arbitre retient la bonne et la tortue exécute la consigne retenue. Le régleur
ajuste un paramètre borné depuis une consigne vocale.

Les fonctions à implémenter et leur fichier, en respectant leurs docstrings
(Purpose, Inputs, Outputs) et leurs commentaires `Indice`. La suite `test/` doit
passer en entier.

- `Arbiter.arbitrer` : `code/arbiter.py`
- `reconnaitre` : `code/gesture_commands.py`
- `LisseurCible.mettre_a_jour` : `code/navigator.py`
- `calculer_consigne` : `code/navigator.py`
- `choisir_meilleure` : `code/object_tracker.py`
- `construire_schema` : `code/regleur.py`

Ne faire que ce que le plan en cours demande.

Interdit : modifier les fichiers de `test/`, changer la signature d'une fonction
existante, ajouter une dépendance.