# Plan 5

1. Dans `code/object_tracker.py`, remplacer le `raise NotImplementedError` de
   `choisir_meilleure` en suivant son docstring et son commentaire `Indice`.
   Ne pas modifier `test/`.

   1. **Relire la signature** : type d'une détection et nom de l'attribut de confiance.
   2. **Liste vide** : renvoyer `None`, sans lever d'exception.
   3. **Parcours** : garder la détection de plus grande confiance rencontrée,
      pas la dernière parcourue (par exemple `max(detections, key=confiance)`).
   4. **Égalité de confiance** : suivre le docstring (en général la première rencontrée est
      conservée avec une comparaison stricte `>`).
   5. **Ne pas modifier** la liste reçue (pas de tri en place).

Tests à faire passer : `test_choisir_meilleure_retient_la_plus_confiante_pas_la_derniere`,
`test_choisir_meilleure_sur_liste_vide_rend_none`.

## Ce que chaque test vérifie

| Test | Comportement attendu | Point du plan |
|------|----------------------|---------------|
| `test_choisir_meilleure_retient_la_plus_confiante_pas_la_derniere` | La plus confiante est renvoyée même si elle n'est pas en fin de liste. | étape 3 |
| `test_choisir_meilleure_sur_liste_vide_rend_none` | Liste vide : `None`. | étape 2 |

## Vérifications avant de lancer

- Le bug typique est d'écraser la « meilleure » à chaque itération, ce qui rend la dernière.
- `max()` sur une liste vide lève `ValueError` : prévoir `default=None` ou un test préalable.
- Lancer les 2 tests ciblés, puis toute la suite, sans toucher à `test/`.