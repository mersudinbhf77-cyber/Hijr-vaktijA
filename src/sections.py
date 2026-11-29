# -*- coding: utf-8 -*-
"""
Promjene scena unutar dugih sura, usklađene sa sadržajem ajeta.
Format: sura -> [(od_ajeta, scena, opis), ...]. Scena se mijenja kad počne taj ajet (glatki prelaz).
Sure koje nisu ovdje imaju jednu scenu, ali kamera mijenja kadar svakih ~3 minute.
"""
from .surah_content import SURAHS

SECTIONS = {
    2: [(1, "gate", "Guidance for the God-conscious"), (30, "garden_house", "Adam in the Garden"),
        (40, "two_seas", "The Children of Israel, the parting of the sea"), (67, "cow_blueprint", "The story of the cow"),
        (124, "kaaba_tawaf", "Abraham raises the House"), (164, "orbits", "Signs in the heavens and the earth"),
        (183, "moon_phases", "Fasting and the new moons"), (196, "kaaba_tawaf", "The pilgrimage"),
        (255, "seven_heavens", "Ayat al-Kursi"), (261, "pasture", "The grain of seven ears"),
        (282, "quill", "The verse of the debt"), (285, "opening_light", "The closing prayer")],
    3: [(1, "mihrab", "The Family of Imran"), (96, "kaaba_tawaf", "The first House"),
        (121, "dunes_stars", "The Battle of Uhud"), (190, "orbits", "Signs for people of understanding")],
    4: [(1, "bonds", "Ties of kinship"), (58, "scales", "Justice and trusts"), (163, "scroll", "Revelation to the prophets")],
    5: [(1, "bonds", "Fulfil your covenants"), (27, "fig_olive", "The two sons of Adam"), (44, "scroll", "Torah and Gospel"),
        (112, "table", "The table spread")],
    6: [(1, "orbits", "The Creator of the heavens"), (74, "moon_phases", "Abraham: the star, the moon, the sun"),
        (95, "pasture", "The splitting of the seed"), (141, "fruit_garden", "Gardens trellised and untrellised")],
    7: [(1, "scroll", "A Book sent down"), (11, "garden_house", "Adam and Iblis"), (46, "heights", "The people of the Heights"),
        (59, "ark_flood", "Noah"), (65, "storm_wind", "Hud and 'Ad"), (73, "rock_city", "Salih and Thamud"),
        (103, "two_seas", "Moses and Pharaoh"), (172, "constellations", "The primordial covenant")],
    9: [(1, "open_door", "Repentance"), (38, "cave", "The two in the cave"), (107, "friday_mosque", "The mosque founded on piety")],
    10: [(1, "orbits", "Signs in creation"), (71, "ark_flood", "Noah"), (90, "two_seas", "The crossing of the sea"),
         (98, "deep_sea", "The people of Jonah")],
    11: [(1, "scroll", "A Book perfected"), (25, "ark_flood", "Noah and the ark"), (50, "storm_wind", "Hud"),
         (61, "rock_city", "Salih"), (84, "scales", "Shu'ayb: give full measure")],
    12: [(1, "well", "The dream and the well"), (21, "chambers", "In the house of al-Aziz"),
         (43, "pasture", "The king's dream"), (58, "caravan_routes", "The brothers' journeys"),
         (94, "morning_light", "The scent of Joseph")],
    16: [(1, "honeycomb", "The command of Allah"), (10, "mercy_rain", "Rain and its gifts"), (65, "honeycomb", "The bee"),
         (90, "scales", "Justice and kindness")],
    17: [(1, "night_journey", "The Night Journey"), (12, "sun", "Night and day as signs"), (78, "night_vigil", "Night prayer"),
         (101, "two_seas", "Moses and Pharaoh")],
    18: [(1, "cave", "The people of the cave"), (32, "fruit_garden", "The owner of two gardens"),
         (60, "two_seas", "Moses and Khidr at the meeting of the seas"), (83, "solid_wall", "Dhul-Qarnayn and the barrier"),
         (107, "gate", "Gardens of Paradise")],
    19: [(1, "mihrab", "Zechariah's prayer"), (16, "palm_stream", "Mary beneath the palm"), (41, "good_tree", "Abraham"),
         (51, "mount_sinai", "Moses at the Mount"), (66, "gates", "The Hereafter")],
    20: [(1, "burning_bush", "The fire on the mountain"), (38, "river_basket", "The infant in the river"),
         (77, "two_seas", "The path through the sea"), (115, "fruit_garden", "Adam in the Garden")],
    21: [(1, "orbits", "Each floating in an orbit"), (51, "burning_bush", "Abraham and the fire"),
         (76, "ark_flood", "Noah"), (87, "deep_sea", "Jonah in the darkness")],
    26: [(1, "quill", "The Clear Book"), (10, "two_seas", "Moses and Pharaoh"), (69, "kaaba_tawaf", "Abraham"),
         (105, "ark_flood", "Noah"), (123, "storm_wind", "Hud"), (141, "rock_city", "Salih"), (176, "good_tree", "The people of the wood")],
    27: [(1, "burning_bush", "Moses and the fire"), (15, "ant_valley", "Solomon and the ant"),
         (20, "dam_gardens", "The Queen of Sheba"), (44, "chambers", "The palace of glass"), (59, "orbits", "Who created the heavens?")],
    28: [(1, "river_basket", "The infant Moses"), (22, "well", "The well of Madyan"), (29, "burning_bush", "The fire on the mountain"),
         (76, "gold_arabesque", "Qarun's treasures")],
    37: [(1, "ranks", "Those ranged in ranks"), (75, "ark_flood", "Noah"), (83, "kaaba_tawaf", "Abraham's sacrifice"),
         (139, "deep_sea", "Jonah")],
}

# paleta "kući" za svaku scenu = paleta sure kojoj je ta scena glavna
SCENE_PALETTE = {}
for _n, _bs, _m1, _m2, _scene, _pal, _d1, _d2 in SURAHS:
    SCENE_PALETTE.setdefault(_scene, _pal)
SCENE_PALETTE.setdefault("pasture", "olive_field")


def sections_for(s):
    """lista (od_ajeta, scena, paleta, opis) za suru s"""
    n = s["number"]
    if n not in SECTIONS:
        return [(1, s["scene"], s["palette"], s["meaning_en"])]
    out = []
    for a, scene, label in SECTIONS[n]:
        pal = s["palette"] if scene == s["scene"] else SCENE_PALETTE.get(scene, s["palette"])
        out.append((a, scene, pal, label))
    return out
