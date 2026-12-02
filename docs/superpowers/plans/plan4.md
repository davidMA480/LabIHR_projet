# Plan 4

1. Dans `code/navigator.py`, remplacer le `raise NotImplementedError` de `calculer_consigne`
   en suivant son docstring et son commentaire `Indice`.
   Ne pas modifier `test/`.

   1. **Relire la signature** : pose de la tortue (x, y, θ), cible, tolérance d'arrivée,
      tolérance de cap, vitesses maximales, forme du résultat (consigne + phase).
   2. **Calculs de base** : `dx`, `dy`, `distance = hypot(dx, dy)`,
      `cap_cible = atan2(dy, dx)`.
   3. **Arrivée d'abord** : si `distance <= tolérance d'arrivée`, consigne nulle
      (vitesses à 0) et phase « arrivée ».
   4. **Erreur de cap** : `erreur = cap_cible − θ`, normalisée dans `[−π, π]`
      (par exemple `atan2(sin(e), cos(e))`).
   5. **Hors tolérance de cap** : tourner sans avancer (vitesse linéaire = 0),
      vitesse angulaire proportionnelle à l'erreur, saturée à `vitesse_angulaire_max`.
   6. **Dans la tolérance de cap** : avancer et corriger le cap en même temps
      (phase « approche »), avec la même saturation de la vitesse angulaire.
   7. **Saturer** les deux vitesses dans les deux sens (borne haute et basse).

Tests à faire passer : `test_cible_droit_devant_et_loin_donne_la_phase_approche`,
`test_cible_derriere_la_tortue_impose_une_rotation_avant_toute_avance`,
`test_erreur_de_cap_extreme_ne_depasse_jamais_vitesse_angulaire_max`.

## Ce que chaque test vérifie

| Test | Comportement attendu | Point du plan |
|------|----------------------|---------------|
| `test_cible_droit_devant_et_loin_donne_la_phase_approche` | Cap aligné, cible loin : on avance, phase approche. | étape 6 |
| `test_cible_derriere_la_tortue_impose_une_rotation_avant_toute_avance` | Erreur de cap d'environ π : vitesse linéaire nulle, rotation seule. | étapes 4 et 5 |
| `test_erreur_de_cap_extreme_ne_depasse_jamais_vitesse_angulaire_max` | Même avec une erreur énorme, `|ω| <= vitesse_angulaire_max`. | étape 7 |

## Vérifications avant de lancer

- L'ordre des cas est la logique : arrivée, puis rotation, puis approche.
- Sans normalisation de l'erreur, la tortue peut faire un tour complet ; avec θ proche de π,
  attention au saut de ±π.
- Lancer les 3 tests ciblés, puis toute la suite, sans toucher à `test/`.