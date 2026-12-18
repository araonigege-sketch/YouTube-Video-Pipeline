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
    "juventus": dict(shirt="#FFFDF7", pattern="stripes", pattern_color="#22282C", shorts="#FFFDF7", socks="#FFFDF7",
                     crest=LOGOS / "juventus.png", name="JUVENTUS"),
    "roma": dict(shirt="#8E2A35", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#8E2A35",
                 crest=LOGOS / "roma.png", name="ROMA"),
    "fiorentina": dict(shirt="#5B3A8C", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#5B3A8C",
                       crest=LOGOS / "fiorentina.png", name="FIORENTINA"),
    "atalanta": dict(shirt="#2B57A3", pattern="stripes", pattern_color="#22282C", shorts="#22282C", socks="#22282C",
                     crest=LOGOS / "atalanta.png", name="ATALANTA"),
    "leverkusen": dict(shirt="#C33A35", pattern=None, pattern_color=None, shorts="#22282C", socks="#C33A35",
                       crest=LOGOS / "leverkusen.png", name="LEVERKUSEN"),
    "bologna": dict(shirt="#B23A3A", pattern="stripes", pattern_color="#22385E", shorts="#FFFDF7", socks="#22385E",
                    crest=None, name="BOLOGNA"),
    "realmadrid": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#FFFDF7", crest=None, name="REAL MADRID"),
    "italy": dict(shirt="#2F6DB5", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#2F6DB5", crest=None, name="ITALY"),
    "spain": dict(shirt="#C8202F", pattern=None, pattern_color=None, shorts="#22385E", socks="#22385E", crest=None, name="SPAIN"),
    "england": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#22385E", socks="#FFFDF7", crest=None, name="ENGLAND"),
    "france": dict(shirt="#22385E", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#C8202F", crest=None, name="FRANCE"),
    "milan03": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#FFFDF7", crest=None, name="AC MILAN"),
    "juve03": dict(shirt="#FFFDF7", pattern="stripes", pattern_color="#22282C", shorts="#FFFDF7", socks="#FFFDF7", crest=None, name="JUVENTUS"),
    "keeper": dict(shirt="#E3B14B", pattern=None, pattern_color=None, shorts="#22282C", socks="#E3B14B", crest=None, name="KEEPER"),
    # Football Telly ep. 3 (Bundesliga)
    "bayern": dict(shirt="#C8202F", pattern=None, pattern_color=None, shorts="#C8202F", socks="#C8202F", crest=LOGOS / "bayern.png", name="FC BAYERN"),
    "dortmund": dict(shirt="#F2C511", pattern=None, pattern_color=None, shorts="#22282C", socks="#F2C511", crest=LOGOS / "dortmund.png", name="BORUSSIA DORTMUND"),
    "hamburg": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#C8202F", socks="#22385E", crest=LOGOS / "hamburg.png", name="HAMBURGER SV"),
    "schalke": dict(shirt="#1F4E9E", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#1F4E9E", crest=LOGOS / "schalke.png", name="SCHALKE 04"),
    "hannover": dict(shirt="#B8333B", pattern=None, pattern_color=None, shorts="#22282C", socks="#22282C", crest=LOGOS / "hannover.png", name="HANNOVER 96"),
    "hoffenheim": dict(shirt="#2F5FA6", pattern=None, pattern_color=None, shorts="#2F5FA6", socks="#2F5FA6", crest=LOGOS / "hoffenheim.png", name="HOFFENHEIM"),
    "leipzig": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#C8202F", socks="#FFFDF7", crest=LOGOS / "leipzig.png", name="RB LEIPZIG"),
    "wolfsburg": dict(shirt="#5C9A57", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#5C9A57", crest=LOGOS / "wolfsburg.png", name="VFL WOLFSBURG"),
    "liverpool": dict(shirt="#C8202F", pattern=None, pattern_color=None, shorts="#C8202F", socks="#C8202F", crest=LOGOS / "liverpool.png", name="LIVERPOOL"),
    "birmingham": dict(shirt="#2F5D9E", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#2F5D9E", crest=LOGOS / "birmingham.png", name="BIRMINGHAM"),
    "germany": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#22282C", socks="#FFFDF7", crest=None, name="GERMANY"),
    "realmadrid_c": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#FFFDF7", crest=LOGOS / "realmadrid.png", name="REAL MADRID"),
    # Football Telly ep. 4 (Real Madrid v Barcelona)
    "barcelona": dict(shirt="#A50044", pattern="stripes", pattern_color="#1F4E9A", shorts="#1F4E9A", socks="#1F4E9A", crest=LOGOS / "barcelona.png", name="FC BARCELONA"),
    "psg": dict(shirt="#1E2F5C", pattern=None, pattern_color=None, shorts="#1E2F5C", socks="#1E2F5C", crest=LOGOS / "psg.png", name="PSG"),
    "chelsea": dict(shirt="#1F4FA0", pattern=None, pattern_color=None, shorts="#1F4FA0", socks="#FFFDF7", crest=LOGOS / "chelsea.png", name="CHELSEA"),
    "atletico": dict(shirt="#FFFDF7", pattern="stripes", pattern_color="#C8202F", shorts="#22385E", socks="#C8202F", crest=LOGOS / "atletico.png", name="ATLÉTICO MADRID"),
    "rennes": dict(shirt="#C8202F", pattern=None, pattern_color=None, shorts="#22282C", socks="#22282C", crest=LOGOS / "rennes.png", name="RENNES"),
    "brazil_y": dict(shirt="#F2C511", pattern=None, pattern_color=None, shorts="#1F4FA0", socks="#FFFDF7", crest=None, name="BRAZIL"),
    # Football Telly ep. 2 (American soccer); crests from logos/ when present
    "sacramento": dict(shirt="#B8333B", pattern=None, pattern_color=None, shorts="#22282C", socks="#B8333B", crest=LOGOS / "sacramento.png", name="SACRAMENTO REPUBLIC"),
    "sanjose": dict(shirt="#2F5FA6", pattern=None, pattern_color=None, shorts="#22282C", socks="#2F5FA6", crest=LOGOS / "sanjose.png", name="SAN JOSE"),
    "galaxy": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#22385E", socks="#FFFDF7", crest=LOGOS / "galaxy.png", name="LA GALAXY"),
    "skc": dict(shirt="#93B1D7", pattern=None, pattern_color=None, shorts="#22385E", socks="#93B1D7", crest=LOGOS / "skc.png", name="SPORTING KC"),
    "sandiego": dict(shirt="#24324F", pattern=None, pattern_color=None, shorts="#24324F", socks="#24324F", crest=LOGOS / "sandiego.png", name="SAN DIEGO FC"),
    "intermiami": dict(shirt="#F2B3C6", pattern=None, pattern_color=None, shorts="#22282C", socks="#F2B3C6", crest=LOGOS / "intermiami.png", name="INTER MIAMI"),
    "lafc": dict(shirt="#22282C", pattern=None, pattern_color=None, shorts="#22282C", socks="#22282C", crest=LOGOS / "lafc.png", name="LAFC"),
    "cosmos": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#2F7D4A", crest=LOGOS / "cosmos.png", name="NEW YORK COSMOS"),
    "toronto": dict(shirt="#C4363F", pattern=None, pattern_color=None, shorts="#C4363F", socks="#C4363F", crest=LOGOS / "toronto.png", name="TORONTO FC"),
    "montreal": dict(shirt="#22282C", pattern="stripes", pattern_color="#2F5D9E", shorts="#22282C", socks="#22282C", crest=LOGOS / "montreal.png", name="CF MONTRÉAL"),
    "minnesota": dict(shirt="#9AA3A8", pattern=None, pattern_color=None, shorts="#9AA3A8", socks="#7FB3D5", crest=LOGOS / "minnesota.png", name="MINNESOTA UNITED"),
    "usa": dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#22385E", socks="#FFFDF7", crest=None, name="USA"),
    "generic_a": dict(shirt="#5C9A57", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#5C9A57", crest=None, name="CLUB"),
    "generic_b": dict(shirt="#E3B14B", pattern=None, pattern_color=None, shorts="#22282C", socks="#E3B14B", crest=None, name="CLUB"),
}


def player(kit: str, number: str | None = None, **over):
    k = KITS[kit]
    d = dict(shirt=k["shirt"], pattern=k["pattern"], pattern_color=k["pattern_color"], sleeves="short",
             legwear="shorts", legwear_color=k["shorts"], socks=k["socks"], shoes="boots", shoe_color="#22282C",
             crest=k["crest"] if k["crest"] and Path(k["crest"]).exists() else None, number=number, collar=None)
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


def chef(**over):
    d = dict(shirt=WHITE, collar=WHITE, legwear="trousers", legwear_color="#3B4650", shoes="shoes", shoe_color="#22282C",
             sleeves="long", cap=None, hair="short", scarf=BRICK)
    d.update(over)
    return d


def official(**over):
    """A city or federation official: dark suit and an Italian tricolour sash (drawn as scarf colours)."""
    d = executive("charcoal", tie=WHITE, pocket=None, pin=GOLD, scarf="#3E8E5A")
    d.update(over)
    return d


def worker(**over):
    d = dict(shirt="#E07B39", legwear="trousers", legwear_color="#3D5A80", shoes="boots", shoe_color="#22282C",
             sleeves="short", cap=GOLD, hair="short")
    d.update(over)
    return d


def youth(kit="italy", number=None, **over):
    d = player(kit, number, **over)
    return d


def crest(name: str) -> Path:
    return LOGOS / f"{name}.png"
