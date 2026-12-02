# Plan 2

1. Dans `code/gesture_commands.py`, remplacer le `raise NotImplementedError` de `reconnaitre`
   en suivant son docstring et son commentaire `Indice`.
   Ne pas modifier `test/`.

   1. **Relire la signature** : structure d'une « main » (paume ouverte ou non, inclinaison),
      type de commande renvoyé, constantes de saturation.
   2. **Règle 1, arrêt d'urgence** : si la paume est ouverte sur n'importe laquelle des mains
      (pas seulement la première), renvoyer l'arrêt. Parcourir toutes les mains.
   3. **Règle 2, avance** : si deux mains sont présentes et qu'aucune n'est ouverte
      (garanti par la règle 1), renvoyer l'avance.
   4. **Règle 3, rotation** : sinon, rotation proportionnelle à l'inclinaison,
      saturée à la vitesse angulaire maximale (borne haute et basse).
   5. **Cas par défaut** : aucune main ou geste non reconnu → commande neutre (arrêt/rien),
      selon le docstring.
   6. **Ne pas réordonner** les règles : l'ordre d'évaluation est la règle de sécurité.

Tests à faire passer : `test_paume_ouverte_declenche_larret_durgence`,
`test_paume_ouverte_en_deuxieme_main_declenche_quand_meme_larret`,
`test_deux_mains_ni_ouvertes_donnent_lavance`,
`test_inclinaison_forte_donne_une_rotation_non_nulle_et_saturee`.

## Ce que chaque test vérifie

| Test | Comportement attendu | Point du plan |
|------|----------------------|---------------|
| `test_paume_ouverte_declenche_larret_durgence` | Une paume ouverte donne l'arrêt. | étape 2 |
| `test_paume_ouverte_en_deuxieme_main_declenche_quand_meme_larret` | La paume ouverte est détectée même sur la 2e main. | étape 2 |
| `test_deux_mains_ni_ouvertes_donnent_lavance` | Deux mains fermées : avance. | étape 3 |
| `test_inclinaison_forte_donne_une_rotation_non_nulle_et_saturee` | Forte inclinaison : rotation non nulle, bornée au maximum. | étape 4 |

## Vérifications avant de lancer

- Le piège classique est de tester l'avance à deux mains avant de regarder toutes les paumes.
- Utiliser `any(...)` sur toutes les mains pour la règle 1.
- Vérifier la saturation dans les deux sens (inclinaison positive et négative).
- Lancer les 4 tests ciblés, puis toute la suite, sans toucher à `test/`.