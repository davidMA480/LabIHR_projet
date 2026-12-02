# Plan 1

1. Dans `code/arbiter.py`, remplacer le `raise NotImplementedError` de `Arbiter.arbitrer`
   en suivant son docstring et son commentaire `Indice`.
   Ne pas modifier `test/`.

   1. **Relire la signature** : type des commandes (priorité, horodatage, vitesses), durée de
      péremption, source de l'heure courante.
   2. **Écarter les commandes périmées** : une commande est périmée si son âge
      (`maintenant - horodatage`) dépasse la durée de péremption. Ne pas écarter une commande
      dont l'horodatage est légèrement dans le futur (âge négatif faible) : elle reste valide
      et n'est pas supprimée.
   3. **Aucune commande valide** : renvoyer la commande d'arrêt (la tortue s'arrête).
   4. **Retenir la plus prioritaire** parmi les commandes valides. Une urgence doit gagner
      même contre une commande normale plus fraîche.
   5. **Égalité de priorité** : retenir la plus récente (horodatage le plus grand).
   6. **Ne pas muter** la liste ou les commandes reçues.

Tests à faire passer : `test_priorite_plus_haute_gagne_entre_deux_commandes_fraiches`,
`test_urgence_bat_une_commande_normale_plus_fraiche_et_plus_prioritaire`,
`test_commande_perimee_est_ecartee_et_la_tortue_sarrete`,
`test_commande_du_futur_proche_reste_valide_et_nest_pas_supprimee`.

## Ce que chaque test vérifie

| Test | Comportement attendu | Point du plan |
|------|----------------------|---------------|
| `test_priorite_plus_haute_gagne_entre_deux_commandes_fraiches` | Deux commandes fraîches : celle de priorité la plus haute est retenue. | étape 4 |
| `test_urgence_bat_une_commande_normale_plus_fraiche_et_plus_prioritaire` | La priorité prime sur la fraîcheur : l'urgence gagne même si elle est plus ancienne. | étapes 4 et 5 |
| `test_commande_perimee_est_ecartee_et_la_tortue_sarrete` | Une commande périmée est ignorée ; s'il n'en reste aucune, résultat = arrêt. | étapes 2 et 3 |
| `test_commande_du_futur_proche_reste_valide_et_nest_pas_supprimee` | Un âge légèrement négatif n'est pas une péremption. | étape 2 |

## Vérifications avant de lancer

- Ordre des opérations : filtrer d'abord les périmées, ensuite seulement choisir. L'inverse
  laisse une commande périmée prioritaire l'emporter.
- Attention à la comparaison de péremption (`>` contre `>=`) et au signe de l'âge.
- Lancer les 4 tests ciblés, puis toute la suite, sans toucher à `test/`.