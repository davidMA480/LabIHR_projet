[1mdiff --git a/code/gesture_commands.py b/code/gesture_commands.py[m
[1mindex d70121b..42975df 100644[m
[1m--- a/code/gesture_commands.py[m
[1m+++ b/code/gesture_commands.py[m
[36m@@ -147,6 +147,32 @@[m [mdef reconnaitre(hands_landmarks: Sequence[Sequence[Any]],[m
 [m
     # Indice : l'ordre d'evaluation EST la regle de securite : paume ouverte sur toutes les mains d'abord, puis avance a deux mains, puis rotation par inclinaison[m
     # Tests : test_paume_ouverte_declenche_larret_durgence, test_paume_ouverte_en_deuxieme_main_declenche_quand_meme_larret, test_deux_mains_ni_ouvertes_donnent_lavance, test_inclinaison_forte_donne_une_rotation_non_nulle_et_saturee[m
[31m-    raise NotImplementedError([m
[31m-        "fonction 'reconnaitre' a implementer (voir l'enonce et les tests cites)"[m
[31m-    )[m
[32m+[m[32m    if not hands_landmarks:[m
[32m+[m[32m        return None[m
[32m+[m
[32m+[m[32m    urgence = False[m
[32m+[m[32m    avance = False[m
[32m+[m[32m    rotation = None[m
[32m+[m
[32m+[m[32m    for landmarks in hands_landmarks:[m
[32m+[m[32m        if analyse_hand(landmarks, image_width, image_height) == "pouce_leve":[m
[32m+[m[32m            urgence = True[m
[32m+[m[32m            break[m
[32m+[m
[32m+[m[32m    if not urgence:[m
[32m+[m[32m        if len(hands_landmarks) == 2:[m
[32m+[m[32m            avance = True[m
[32m+[m[32m        else:[m
[32m+[m[32m            inclinaison = inclinaison_main(landmarks, image_width, image_height, min_vector_norm)[m
[32m+[m[32m            if inclinaison is not None:[m
[32m+[m[32m                rotation = math.radians(inclinaison) * projet_cfg["angular_gain"][m
[32m+[m[32m                rotation = max(-projet_cfg["vitesse_angulaire_max"], min(rotation, projet_cfg["vitesse_angulaire_max"]))[m
[32m+[m
[32m+[m[32m    if urgence:[m
[32m+[m[32m        return Geste("arret_durgence", Twist(0.0, 0.0), urgence=True)[m
[32m+[m[32m    elif avance:[m
[32m+[m[32m        return Geste("avance", Twist(projet_cfg["vitesse_lineaire"], 0.0))[m
[32m+[m[32m    elif rotation is not None:[m
[32m+[m[32m        return Geste("rotation", Twist(0.0, rotation))[m
[32m+[m[32m    else:[m
[32m+[m[32m        return None[m
