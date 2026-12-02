# Plan 3

1. Dans `code/navigator.py`, remplacer le `raise NotImplementedError` de
   `LisseurCible.mettre_a_jour` en suivant son docstring et son commentaire `Indice`.
   Ne pas modifier `test/`.

   1. **Relire l'état de la classe** : attributs stockant la valeur lissée, `alpha`,
      indicateur « aucune mesure encore reçue ».
   2. **Première mesure** : si aucune valeur n'est mémorisée, l'adopter telle quelle
      (sans lissage, sans démarrage à 0) et la renvoyer.
   3. **Mesures suivantes** : filtre exponentiel
      `lisse = lisse + alpha × (mesure − lisse)`, appliqué à chaque composante (x et y).
   4. **Mémoriser** la nouvelle valeur lissée, puis la renvoyer.
   5. **Ne pas modifier** `alpha` ni la mesure reçue.

Tests à faire passer : `test_premiere_mesure_est_adoptee_telle_quelle_sans_lissage`,
`test_deuxieme_mesure_se_deplace_de_exactement_alpha_vers_la_nouvelle_valeur`.

## Ce que chaque test vérifie

| Test | Comportement attendu | Point du plan |
|------|----------------------|---------------|
| `test_premiere_mesure_est_adoptee_telle_quelle_sans_lissage` | Le premier appel renvoie exactement la mesure. | étape 2 |
| `test_deuxieme_mesure_se_deplace_de_exactement_alpha_vers_la_nouvelle_valeur` | Deuxième appel : déplacement de `alpha × écart`. | étape 3 |

## Vérifications avant de lancer

- Ne pas confondre `alpha` et `1 − alpha` : avec `alpha = 1`, le résultat doit valoir
  la nouvelle mesure.
- Le test du premier appel échoue si l'état est initialisé à `(0, 0)` au lieu de `None`.
- Lancer les 2 tests ciblés, puis toute la suite, sans toucher à `test/`.