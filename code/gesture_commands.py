"""
gesture_commands.py - Traduire les gestes de la main en consignes pour la tortue.

Projet de session. C'est ici que le DEVOIR 1 est reutilise : la decision "pouce leve"
et le comptage des doigts replies viennent de `thumb_detector`, sans une ligne
recopiee. Le Projet ajoute l'orientation de la main et l'arret d'urgence.

Fonctions pures, testables sans camera ni MediaPipe.

Vocabulaire gestuel
-------------------

    paume ouverte (0 doigt replie)  -> ARRET D'URGENCE, l'emporte sur tout
    pouce leve, une main            -> rotation, proportionnelle a l'inclinaison
    deux mains detectees            -> avance
    autre                           -> aucune consigne, la modalite se tait

Ce que faisait le rendu Projet2
-------------------------------
`banano.py` calculait l'orientation de la main entre le bout du pouce et la base de
l'auriculaire, puis ecrivait `cmd.angular.z = angle` : l'angle EN RADIANS devenait
directement une vitesse angulaire. Une main inclinee d'un quart de tour commandait
donc 1,57 rad/s, et une main a l'envers 3,14 rad/s. Il n'y avait ni gain, ni
saturation, ni zone morte, si bien que la tortue tournait en permanence des qu'une
main etait vue, meme immobile et droite.

Trois corrections ici : un gain et une saturation lus dans la configuration, une zone
morte autour de la verticale pour qu'une main a peu pres droite ne commande rien, et
un arret d'urgence qui n'existait dans aucun rendu.
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

# Le Devoir 1 est reutilise tel quel : c'est l'integration que le Projet demande.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "Devoir1" / "code"))

from ihr_ros.backends.base import Twist  # noqa: E402
from ihr_ros.geometry import angle_between  # noqa: E402

from thumb_detector import (  # noqa: E402
    PINKY_MCP,
    THUMB_TIP,
    analyse_hand,
    count_folded_fingers,
    hand_metrics,
    to_pixels,
)

#: Zone morte autour de la verticale, en degres. En deca, la main est jugee droite
#: et ne commande aucune rotation. Sans elle, la main tremble et la tortue aussi.
ZONE_MORTE_DEG = 12.0

#: Vecteur vertical ascendant du repere image.
IMAGE_UP = (0.0, -1.0)


@dataclass(frozen=True)
class Geste:
    """Geste reconnu sur une trame."""

    nom: str
    twist: Twist
    urgence: bool = False
    detail: str = ""

    def describe(self) -> str:
        """Ligne courte pour l'affichage tete haute."""
        marque = "URGENCE " if self.urgence else ""
        return f"{marque}{self.nom}{' - ' + self.detail if self.detail else ''}"


def inclinaison_main(landmarks: Sequence[Any],
                     image_width: int,
                     image_height: int,
                     min_vector_norm: float) -> float | None:
    """
    --------------------------------------------------------------------------
    Purpose:
        Mesurer l'inclinaison de la main par rapport a la verticale, SIGNEE, en
        degres. Positif quand la main penche vers la gauche de l'image, ce qui
        commandera une rotation a gauche.

        Le vecteur choisi va de la base de l'auriculaire au bout du pouce, comme
        dans le rendu Projet2 : il traverse la paume et reste stable quand les
        doigts bougent.

    Inputs:
        landmarks (Sequence): 21 points de repere normalises
        image_width (int): largeur de l'image, pixels
        image_height (int): hauteur de l'image, pixels
        min_vector_norm (float): norme sous laquelle le vecteur est degenere

    Outputs:
        angle (float | None): angle signe en degres, None si degenere
    --------------------------------------------------------------------------
    """
    points = to_pixels(landmarks, image_width, image_height)
    base = points[PINKY_MCP]
    pointe = points[THUMB_TIP]
    vecteur = (pointe[0] - base[0], pointe[1] - base[1])

    amplitude = angle_between(vecteur, IMAGE_UP, min_vector_norm)
    if amplitude is None:
        return None

    # Le produit vectoriel en 2D donne le SENS. `angle_between` rend une amplitude
    # non signee, qui ne distingue pas une main penchee a gauche d'une main penchee
    # a droite : sans ce signe, la tortue tournerait toujours du meme cote.
    croix = vecteur[0] * IMAGE_UP[1] - vecteur[1] * IMAGE_UP[0]
    signe = -1.0 if croix > 0 else 1.0
    return math.degrees(amplitude) * signe


def reconnaitre(hands_landmarks: Sequence[Sequence[Any]],
                image_width: int,
                image_height: int,
                devoir1_cfg: dict[str, Any],
                projet_cfg: dict[str, Any],
                min_vector_norm: float | None = None) -> Geste | None:
    if not hands_landmarks:
        return None

    verdicts = [analyse_hand(main, image_width, image_height, devoir1_cfg)
                for main in hands_landmarks]

    echelle_min = float(devoir1_cfg["min_hand_scale_px"])
    doigts_ouverte = int(projet_cfg["gesture_open_hand_fingers"])
    if any(v.hand_scale_px >= echelle_min and v.folded_fingers == doigts_ouverte
           for v in verdicts):
        return Geste("arret_urgence", Twist(0.0, 0.0), urgence=True,
                     detail="paume ouverte")

    if len(hands_landmarks) >= int(projet_cfg["gesture_go_hands"]):
        return Geste("avance", Twist(float(projet_cfg["linear_speed"]), 0.0))

    if not verdicts[0].is_up:
        return None

    seuil = float(devoir1_cfg["min_vector_norm"]) if min_vector_norm is None else min_vector_norm
    angle = inclinaison_main(hands_landmarks[0], image_width, image_height, seuil)
    if angle is None or abs(angle) < ZONE_MORTE_DEG:
        return Geste("pouce_leve_neutre", Twist(0.0, 0.0))

    vmax = float(projet_cfg["vitesse_angulaire_max"])
    rotation = math.radians(angle) * float(projet_cfg["angular_gain"])
    rotation = max(-vmax, min(vmax, rotation))
    return Geste("pouce_leve_rotation", Twist(0.0, rotation), detail=f"{angle:.0f} deg")
