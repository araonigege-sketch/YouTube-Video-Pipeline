"""Role presets: how each kind of character dresses. A character's clothes come from its role and personality
(owner, 2026-12-16): players in full kit, executives in suits, investors sharper still, fans in scarves.

Use:  Char(c, x, y, s, face, **player(MILAN_KIT), hair="short")   or   **executive("navy", tie=GOLD)
"""
from __future__ import annotations

from pathlib import Path

LOGOS = Path(__file__).resolve().parent / "logos"

INK = "#165A5C"
CREAM = "#FBF5E6"
WHITE = "#FFFDF7"
GOLD = "#E3B14B"
BRICK = "#C75D4D"
MONEY = "#5C9A57"

SUIT = {"charcoal": "#3B4650", "navy": "#2E4766", "grey": "#7D8A90", "camel": "#B98D5E", "ink": INK, "black": "#22282C"}

# club kits (muted to sit on the paper palette) and their crests
KITS = {
    "milan": dict(shirt="#C0453C", pattern="stripes", pattern_color="#22282C", shorts=WHITE, socks="#22282C",
                  crest=LOGOS / "milan.png", name="AC MILAN"),
    "inter": dict(shirt="#2F5D9E", pattern="stripes", pattern_color="#22282C", shorts="#22282C", socks="#22282C",
                  crest=LOGOS / "inter.png", name="INTER"),
    "como": dict(shirt="#3D6C9A", pattern=None, pattern_color=None, shorts="#3D6C9A", socks="#3D6C9A",
                 crest=LOGOS / "como.png", name="COMO"),
}


def player(kit: str, number: str | None = None, **over):
    k = KITS[kit]
    d = dict(shirt=k["shirt"], pattern=k["pattern"], pattern_color=k["pattern_color"], sleeves="short",
             legwear="shorts", legwear_color=k["shorts"], socks=k["socks"], shoes="boots", shoe_color="#22282C",
             crest=k["crest"], number=number, collar=None)
    d.update(over)
    return d


def executive(suit: str = "charcoal", tie: str = GOLD, pocket: str | None = WHITE, pin: str | None = None, **over):
    s = SUIT.get(suit, suit)
    d = dict(shirt=WHITE, jacket=s, tie=tie, legwear="trousers", legwear_color=s, shoes="shoes", shoe_color="#22282C",
             pocket=pocket, pin=pin, sleeves="long")
    d.update(over)
    return d


def investor(**over):
    d = executive("navy", tie=BRICK, pocket=WHITE, pin="#C0453C", sunglasses=True, hair="slick")
    d.update(over)
    return d


def host(**over):
    """The channel's narrator: mustard sweater over a collar, chinos, brown shoes, round glasses."""
    d = dict(shirt=GOLD, collar=WHITE, legwear="trousers", legwear_color="#9C7B57", shoes="shoes", shoe_color="#6B4A2E",
             hair="quiff", glasses=True, sleeves="long", cuffs=False, belt="#6B4A2E")
    d.update(over)
    return d


def fan(kit: str, **over):
    k = KITS[kit]
    d = dict(shirt=k["shirt"], pattern=k["pattern"], pattern_color=k["pattern_color"], scarf=k["shirt"],
             legwear="trousers", legwear_color="#4A5A6A", shoes="shoes", shoe_color="#22282C", sleeves="long")
    d.update(over)
    return d


def casual(top: str = "#7FA6A0", legs: str = "#4A5A6A", **over):
    d = dict(shirt=top, legwear="trousers", legwear_color=legs, shoes="shoes", shoe_color="#22282C", sleeves="long")
    d.update(over)
    return d


def crest(name: str) -> Path:
    return LOGOS / f"{name}.png"
