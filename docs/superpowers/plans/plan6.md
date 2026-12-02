# Plan 6

1. Dans `code/regleur.py`, remplacer le `raise NotImplementedError` de `construire_schema`
   en suivant son docstring et son commentaire `Indice`.
   Ne pas modifier `test/`.

   1. **Relire la signature** : ce que représentent les noms déclarés (liste, dictionnaire,
      registre de réglages) et la forme attendue du schéma (JSON Schema ou autre).
   2. **Construire la clé `enum`** à partir des noms déclarés (par exemple `list(noms)`),
      jamais à partir d'une liste écrite en dur dans le code.
   3. **Reste du schéma** : type, champs requis, etc., selon le docstring.
   4. **Ne pas figer** les valeurs : un ajout ou un retrait dans les noms déclarés doit se
      refléter dans le schéma.

Tests à faire passer : `test_construire_schema_enumere_les_noms_declares`.

## Ce que chaque test vérifie

| Test | Comportement attendu | Point du plan |
|------|----------------------|---------------|
| `test_construire_schema_enumere_les_noms_declares` | L'`enum` du schéma contient exactement les noms déclarés, pas une liste fixe. | étapes 2 et 4 |

## Vérifications avant de lancer

- Le test passe peut-être avec une liste en dur si les noms fournis sont les mêmes.
  Essayer avec d'autres noms pour vérifier que l'`enum` suit bien l'entrée.
- Vérifier l'ordre des valeurs (conserver l'ordre des noms déclarés sauf indication contraire).
- Lancer le test ciblé, puis toute la suite, sans toucher à `test/`.