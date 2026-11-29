# -*- coding: utf-8 -*-
"""Palete boja. Sve su tamne s toplim/hladnim svjetlom – moderni 'line-art + glow' stil."""

PALETTES = {
    # sky_top, sky_bottom, line (glavna linija), line2 (sekundarna), fill (silueta), fill2, glow, star
    "dawn_gold":      dict(sky_top="#0b1026", sky_bottom="#6b3a2a", line="#ffd27a", line2="#ffb86b", fill="#0a0d1c", fill2="#1a1530", glow="#ffb347", star="#fff3d6"),
    "blueprint":      dict(sky_top="#0a2a5c", sky_bottom="#0d3b7a", line="#e8f3ff", line2="#8cc4ff", fill="#0b2f66", fill2="#123f82", glow="#9fd0ff", star="#cfe6ff"),
    "ruby_night":     dict(sky_top="#12060f", sky_bottom="#4a1426", line="#ffcf9e", line2="#ff8f8f", fill="#10050c", fill2="#2a0c19", glow="#ff9a6b", star="#ffe9dc"),
    "rose_dusk":      dict(sky_top="#1b0f24", sky_bottom="#7a3d5c", line="#ffd9c2", line2="#f5a3b5", fill="#140a1b", fill2="#2b1736", glow="#ffb3a1", star="#fff0f4"),
    "emerald_gold":   dict(sky_top="#03140f", sky_bottom="#0f4a3a", line="#f2d27a", line2="#9fe3c4", fill="#021009", fill2="#0a2a20", glow="#e8c35a", star="#f6f1d8"),
    "olive_field":    dict(sky_top="#0c1408", sky_bottom="#4b5a26", line="#f4e3a1", line2="#c9df8a", fill="#0a1006", fill2="#1d2810", glow="#e9d27a", star="#fbf6dc"),
    "twilight_violet":dict(sky_top="#0d0820", sky_bottom="#4b2c6e", line="#f3d9ff", line2="#c3a6ff", fill="#0a0618", fill2="#1f1438", glow="#d0a8ff", star="#f6eeff"),
    "sand_night":     dict(sky_top="#070b1c", sky_bottom="#3c2f45", line="#f5d9a8", line2="#d8b27c", fill="#140f14", fill2="#2b2025", glow="#f0c27b", star="#fff6e0"),
    "ember":          dict(sky_top="#0d0605", sky_bottom="#5a1d0c", line="#ffc27a", line2="#ff7a45", fill="#0a0403", fill2="#241008", glow="#ff7b2e", star="#ffe0c2"),
    "abyss_teal":     dict(sky_top="#010d14", sky_bottom="#0b4a55", line="#bff6f0", line2="#62d6d0", fill="#01080c", fill2="#06303a", glow="#5ee0d6", star="#e6fffb"),
    "storm_slate":    dict(sky_top="#06090f", sky_bottom="#2c3a4a", line="#dfe9f5", line2="#9fb6cf", fill="#05070b", fill2="#141c26", glow="#b8d4ff", star="#eef4ff"),
    "moon_indigo":    dict(sky_top="#04061a", sky_bottom="#1d2560", line="#f1ecd2", line2="#a9b6ff", fill="#03040f", fill2="#0f1440", glow="#c9c3ff", star="#ffffff"),
    "sandstone":      dict(sky_top="#140b08", sky_bottom="#7a4a2c", line="#ffe0b5", line2="#f0a46b", fill="#120905", fill2="#3a2214", glow="#ffb876", star="#fff1e0"),
    "honey":          dict(sky_top="#140c02", sky_bottom="#6a4206", line="#ffd66b", line2="#ffb020", fill="#110a02", fill2="#2e1d05", glow="#ffbf3a", star="#fff5d1"),
    "cave_amber":     dict(sky_top="#0a0705", sky_bottom="#2a1a10", line="#ffd08a", line2="#c98a4a", fill="#070504", fill2="#1a120c", glow="#ffb35c", star="#fff0d4"),
    "cosmic_blue":    dict(sky_top="#02030c", sky_bottom="#0c1b45", line="#d9ecff", line2="#7fb2ff", fill="#02030a", fill2="#0a1230", glow="#7fb8ff", star="#ffffff"),
    "night_gold":     dict(sky_top="#05060d", sky_bottom="#1d1a2e", line="#ffd98a", line2="#e8b85a", fill="#040509", fill2="#14121f", glow="#ffc95c", star="#fff7e0"),
    "silver_night":   dict(sky_top="#05070a", sky_bottom="#2a3038", line="#eef2f7", line2="#b6c2cf", fill="#040507", fill2="#151a20", glow="#d6e2f0", star="#ffffff"),
    "marble":         dict(sky_top="#0e0f12", sky_bottom="#3d3a40", line="#f4eee6", line2="#cfc3b5", fill="#0b0b0e", fill2="#1f1e24", glow="#efe2cf", star="#fffaf2"),
    "parchment":      dict(sky_top="#120d07", sky_bottom="#4d3a22", line="#fbe7c2", line2="#d9b27c", fill="#0e0a05", fill2="#2b2012", glow="#f2c98a", star="#fff6e4"),
    "dusk_contrast":  dict(sky_top="#05060a", sky_bottom="#3a2a1e", line="#fff1d6", line2="#8fa8c8", fill="#040507", fill2="#1a1612", glow="#ffd9a0", star="#ffffff"),
    "steel":          dict(sky_top="#06080b", sky_bottom="#2b333d", line="#e6eef7", line2="#8ea3ba", fill="#05070a", fill2="#161c24", glow="#a8c4e6", star="#f5f9ff"),
}


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
