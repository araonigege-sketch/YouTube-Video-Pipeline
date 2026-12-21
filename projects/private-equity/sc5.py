"""Part 10 — what it means for supporters: Inter's turnaround under Oaktree, the trade-offs (prices, kick-offs, overseas
games, multi-club), the German protests; the ending: loyalty nobody bought."""
import math
import random

from common import *  # noqa: F401,F403
from sc1 import PE, fans_row
from sc2 import crest_card


# ================================================================ 852.3 "So what does all this mean for supporters?"
def for_supporters(c, sh, t0, t1):
    bg(sh, "sky")
    fans_row(c, sh, t0, t1, 360, 6, [MILAN_FAN, INTER_FAN, ATLETI_FAN, CHELSEA_FAN, LFC_FAN, GER_FAN], pose="rest", seed=100, gap=240)
    c.item(sh, p.question(120), 960, 300, 1, t0 + 0.3, "pop")


# 855.3 "Institutional money can bring real benefits. Capital, stronger financial management, better infrastructure and commercial expertise."
def benefits(c, sh, t0, t1):
    bg(sh, "paper")
    label(c, sh, t0 + 0.05, "REAL BENEFITS", 960, 150, "pill", 48)
    for k, (w, txt, col) in enumerate((("Capital,", "CAPITAL", MONEY), ("stronger financial", "FINANCIAL MANAGEMENT", "#7FA6A0"),
                                       ("better infrastructure", "INFRASTRUCTURE", MUSTARD), ("commercial expertise.", "COMMERCIAL EXPERTISE", SKY))):
        c.item(sh, f'<rect x="-360" y="-60" width="720" height="120" rx="18" fill="{col}" {p.S}/>' + p._t(txt, 0, 16, 40, WHITE if col == MONEY else INK), 960, 330 + k * 160, 1, W(c, w, t0) - 0.2, "right")


# 864.1 "Look at Inter. In the twenty twenty-three to twenty-four season, the club lost €35.7 million."
def inter_loss(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, crest_card("inter", 150, "INT"), 360, 300, 1, t0 + 0.05, "pop")
    base = 460
    sh.add(f'<line x1="640" y1="{base}" x2="1700" y2="{base}" {p.S} stroke-width="6"/>')
    tl = W(c, "lost €35.7 million.", t0) - 0.3
    c.item(sh, f'<rect x="-120" y="0" width="240" height="214" fill="{BRICK}" {p.S}/>', 840, base, 1, tl, "grow")
    c.handwrite(sh, tl + 0.4, "−€35.7m", 840, base + 300, 72, BRICK, anchor="middle")
    label(c, sh, t0 + 0.2, "2023–24", 840, base - 50, "plain", 34)


# 871.5 "After Oaktree took over, Inter made a profit of €35.4 million the following season, and €22.7 million the season after that."
def inter_profit(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, crest_card("inter", 150, "INT"), 360, 300, 1, None)
    c.item(sh, firm_card("Oaktree", col="#2F7D4A"), 360, 560, 1, W(c, "After Oaktree", t0) - 0.1, "pop")
    base = 560
    sh.add(f'<line x1="640" y1="{base}" x2="1700" y2="{base}" {p.S} stroke-width="6"/>')
    c.item(sh, f'<rect x="-120" y="0" width="240" height="214" fill="{BRICK}" {p.S}/>', 840, base, 1, None)
    label(c, sh, t0, "2023–24 −€35.7m", 840, base + 260, "plain", 30, color=BRICK)
    tp = W(c, "€35.4 million", t0) - 0.3
    c.item(sh, f'<rect x="-120" y="-212" width="240" height="212" fill="{MONEY}" {p.S}/>', 1180, base, 1, tp, "grow")
    c.handwrite(sh, tp + 0.4, "+€35.4m", 1180, base - 250, 64, MONEY, anchor="middle")
    label(c, sh, tp, "2024–25", 1180, base + 50, "plain", 30)
    t2 = W(c, "€22.7 million", t0) - 0.3
    c.item(sh, f'<rect x="-120" y="-136" width="240" height="136" fill="{MONEY}" {p.S}/>', 1520, base, 1, t2, "grow")
    c.handwrite(sh, t2 + 0.4, "+€22.7m", 1520, base - 174, 64, MONEY, anchor="middle")
    label(c, sh, t2, "2025–26", 1520, base + 50, "plain", 30)


# 881.9 "Sporting success and cost-cutting played a big part. But the change in ownership coincided with a real financial turnaround."
def turnaround(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.trophy("big"), 420, 520, 0.7, W(c, "Sporting success", t0) - 0.2, "pop")
    label(c, sh, W(c, "Sporting success", t0), "SPORTING SUCCESS", 420, 760, "tag", 32)
    sc = (f'<circle cx="-60" cy="60" r="44" fill="none" stroke="{INK}" stroke-width="14"/><circle cx="60" cy="60" r="44" fill="none" stroke="{INK}" stroke-width="14"/>'
          f'<path d="M-40 30 L120 -200 L90 -210 L0 10 Z" fill="#9AA3A8" {p.S} stroke-width="5"/><path d="M40 30 L-120 -200 L-90 -210 L0 10 Z" fill="#9AA3A8" {p.S} stroke-width="5"/>')
    c.item(sh, sc, 860, 540, 0.8, W(c, "cost-cutting", t0) - 0.2, "pop")
    label(c, sh, W(c, "cost-cutting", t0), "COST-CUTTING", 860, 760, "tag", 32)
    tt = W(c, "financial turnaround.", t0) - 0.6
    curve = f'<path d="M1180 760 C 1300 860 1400 800 1500 600 S 1650 380 1760 320" fill="none" stroke="{MONEY}" stroke-width="16" stroke-linecap="round" stroke-dasharray="1100" stroke-dashoffset="1100" id="ta{sh.i}"/>'
    sh.add(curve)
    c.draw_on(f"#ta{sh.i}", tt, 1.0, 1100)
    label(c, sh, tt + 0.6, "A REAL TURNAROUND", 1470, 220, "pill", 36)


# 890.5 "There's a trade-off, though. Investment managers and supporters don't always want the same things."
def trade_off(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 520, 1010, 1.2, FUND, face=1, pose="point", t0=t0, t1=t1, seed=104)
    fan = char(c, sh, 1400, 1010, 1.2, INTER_FAN, face=-1, pose="cross", mouth="frown", t0=t0, t1=t1, seed=105)
    c.item(sh, Y.scale(f'<g transform="translate(0 -30)">{p.cash_stack(2, 120)}</g>', f'<g transform="translate(0 -40)"><path d="M0 40 C-80 -10 -50 -80 0 -40 C50 -80 80 -10 0 40 Z" fill="{BRICK}" {p.S}/></g>', -6),
           960, 640, 0.9, t0 + 0.1, "pop")
    label(c, sh, t0 + 0.2, "A TRADE-OFF", 960, 130, "tag", 44)


# 896.5 "Ticket prices, kick-off times, overseas matches and multi-club deals can all become flashpoints."
def flashpoints(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (w, txt) in enumerate((("Ticket prices,", "TICKET PRICES"), ("kick-off times,", "KICK-OFF TIMES"), ("overseas matches", "OVERSEAS MATCHES"), ("multi-club deals", "MULTI-CLUB DEALS"))):
        x, y = 500 + (k % 2) * 920, 360 + (k // 2) * 320
        tk = W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-320" y="-80" width="640" height="160" rx="20" fill="{CREAM}" {p.S}/>' + p._t(txt, 0, 16, 40, INK), x, y, 1, tk, "pop")
        c.item(sh, p.bolt(BRICK, 0.6) if hasattr(p, "bolt") else p.sparkle_star(30, BRICK), x + 300, y - 80, 1, tk + 0.2, "pop")
    label(c, sh, W(c, "flashpoints.", t0) - 0.3, "FLASHPOINTS", 960, 960, "red", 44)


# 903.7 "In Germany, fans protested so strongly that the league abandoned its plan to sell a share of its media business to an investor in February 2024."
def german_protests(c, sh, t0, t1):
    bg(sh, "sky")
    terr = terrace(5, 1920, 560, ("#22282C", "#F2C511", WHITE, BRICK), seed=6)
    c.item(sh, f'<rect x="0" y="540" width="1920" height="360" fill="#B8AE98"/>' + terr, 0, 0, 1, None, bleed=True)
    tp = W(c, "fans protested", t0) - 0.2
    r = random.Random(4)
    for k in range(18):
        b = c.item(sh, f'<circle r="16" fill="#D7E35A" {p.S} stroke-width="3"/>', 200 + r.random() * 1500, 620 + r.random() * 120, 1, tp + k * 0.05, "pop")
        c.tween(b, tp + k * 0.05, 0.9, "translate(0 0) scale(1)", f"translate({r.uniform(-80, 80):.0f} {250 + r.random() * 60:.0f}) scale(1)", "power1.in")   # land on the pitch edge, in frame
    c.item(sh, badge("bundesliga", 70, "BUNDESLIGA"), 360, 220, 1, W(c, "In Germany,", t0) - 0.1, "pop")
    cal(c, sh, W(c, "February 2024.", t0) - 0.3, "FEBRUARY", "2024", 1620, 220, 0.55, tab="#C8202F")
    ta = W(c, "abandoned its plan", t0) - 0.2
    c.item(sh, f'<rect x="-280" y="-60" width="560" height="120" rx="12" fill="{CREAM}"/><rect x="-270" y="-50" width="540" height="100" rx="10" fill="none" stroke="{BRICK}" stroke-width="8"/>'
           + p._t("INVESTOR PLAN DROPPED", 0, 16, 38, BRICK), 960, 300, 1, ta, "stamp", rot=-5, sfx="stamp")


# 913.7 "So the real question isn't whether football should accept outside money. It's what football should be willing to give up in exchange for it."
def real_question(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.signboard("OUTSIDE MONEY: YES OR NO?", 700, WHITE, INK, 40), 960, 190, 1, t0 + 0.1, "pop")
    c.strike(sh, W(c, "isn’t whether", t0) + 0.6, 960, 190, 640)
    tg = W(c, "willing to give up", t0) - 0.2
    c.item(sh, Y.scale(f'<g transform="translate(0 -30)">{money_pile(2)}</g>', f'<g transform="translate(0 -40)"><path d="M0 40 C-80 -10 -50 -80 0 -40 C50 -80 80 -10 0 40 Z" fill="{BRICK}" {p.S}/></g>', 0),
           960, 920, 1.0, tg, "pop")
    label(c, sh, tg + 0.3, "WHAT IS FOOTBALL WILLING TO GIVE UP?", 960, 330, "tag", 38)


# 922.5 "There's something rather unusual about the asset these investment firms are buying."
def unusual_asset(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 520, 1010, 1.2, FUND, face=1, pose="think", t0=t0, t1=t1, seed=108)
    c.item(sh, crest_card("milan", 150, "ACM"), 1300, 480, 1, t0 + 0.1, "pop")
    c.item(sh, p.magnifier(110), 1480, 640, 1, t0 + 0.5, "pop")
    label(c, sh, t0 + 0.3, "AN UNUSUAL ASSET", 1300, 200, "tag", 40)


# 927.8 "A football club can lose its best players, replace its manager, change its owners and spend years without winning anything."
def loses_everything(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (w, txt) in enumerate((("lose its best players,", "BEST PLAYERS GONE"), ("replace its manager,", "NEW MANAGER"), ("change its owners", "NEW OWNERS"), ("without winning anything.", "NO TROPHIES"))):
        x = 300 + k * 440
        tk = W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-200" y="-200" width="400" height="400" rx="30" fill="{CREAM}" {p.S}/>' + p._t(txt, 0, 150, 28, INK), x, 540, 1, tk, "pop")
        icon = [f'<circle r="50" fill="{FACE}" {p.S}/><rect x="-60" y="50" width="120" height="80" rx="20" fill="{INTER_B}" {p.S}/>',
                f'<circle r="50" fill="{FACE}" {p.S}/><rect x="-60" y="50" width="120" height="80" rx="20" fill="#22282C" {p.S}/>',
                f'<rect x="-80" y="-40" width="160" height="100" rx="12" fill="{PE}" {p.S}/>' + p._t("€", 0, 30, 60, WHITE),
                Y.trophy("small")][k]
        c.item(sh, icon, x, 480, 0.9 if k < 3 else 0.6, tk + 0.15, "pop")
        c.item(sh, p.stamp_x(70), x + 120, 400, 1, tk + 0.4, "stamp")


# 935.8 "And thousands of people will still turn up to watch it."
def still_turn_up(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, f'<rect x="0" y="420" width="1920" height="480" fill="#B8AE98"/>' + terrace(7, 1920, 440, (MILAN_R, "#22282C", WHITE, INTER_B), seed=9), 0, 0, 1, None, bleed=True)
    fn = char(c, sh, 960, 1060, 1.2, MILAN_FAN, face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=110)
    fn.jump(t0 + 0.6, 60)
    label(c, sh, t0 + 0.3, "THEY STILL TURN UP", 960, 200, "pill", 48)


# 939.6 "That loyalty is one of the most valuable things in European football. It's also something no investment firm created."
def loyalty_value(c, sh, t0, t1):
    bg(sh, "paper")
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 640, 560, 2.2, t0 + 0.05, "pop")
    c.item(sh, price_tag("PRICELESS", 260, MUSTARD, INK), 900, 340, 1, W(c, "most valuable", t0) - 0.2, "pop", rot=-8)
    tn = W(c, "no investment firm created.", t0) - 0.5
    c.item(sh, tower("THE FUNDS", 340, 420), 1460, 900, 0.9, tn - 0.3, "up")
    c.item(sh, p.stamp_x(120), 1460, 720, 1, tn + 0.3, "stamp")   # under the nameplate, which stays readable


# 947.3 "Private equity might bring the money that builds the next generation of stadiums, takes clubs into new markets and transforms the economics of the game."
def might_bring(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.new_stadium(620, PE, None), 420, 900, 1, W(c, "next generation of stadiums,", t0) - 0.4, "up")
    globe = f'<circle r="140" fill="#CFE0DC" {p.S} stroke-width="7"/><path d="M-90 -50 q 40 -60 100 -20 q 20 60 -40 80 Z M20 40 q 60 -20 80 40 q -60 30 -80 -40 Z" fill="#E4D8B8" {p.S} stroke-width="4"/>'
    c.item(sh, globe, 1000, 560, 1, W(c, "new markets", t0) - 0.2, "pop")
    grow = f'<path d="M-160 120 C -60 80 40 0 160 -120" fill="none" stroke="{MONEY}" stroke-width="18" stroke-linecap="round"/><path d="M120 -130 L170 -130 L170 -80" fill="none" stroke="{MONEY}" stroke-width="18"/>'
    c.item(sh, grow, 1560, 560, 1, W(c, "transforms the economics", t0) - 0.2, "pop")
    label(c, sh, t0 + 0.1, "WHAT THE MONEY COULD BUILD", 960, 150, "tag", 40)


# 956.4 "But the most successful investors will have to understand something that doesn't appear on a balance sheet."
def not_on_sheet(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("BALANCE SHEET", 3, 600, "#E9D9C9"), 760, 560, 1, t0 + 0.05, "up")
    for k, txt in enumerate(("stadium", "players", "TV rights")):          # what a balance sheet does hold
        # one pencil at a time: it comes in 0.42 s before a word and is gone 0.6 s after it (spacing ≥ d + 1.02)
        c.handwrite(sh, t0 + 0.4 + k * 1.45, txt, 760, 548 + k * 58, 46, INK, d=0.4, anchor="middle", surface="cream")
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 1440, 520, 1.1, W(c, "doesn’t appear", t0) - 0.2, "pop")
    label(c, sh, W(c, "balance sheet.", t0) - 0.3, "NOT ON THE BALANCE SHEET", 1440, 740, "red", 34)


# 962.3 "Football supporters can spend their entire lives investing in a club without ever expecting a financial return."
def lifetime(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (s_, look) in enumerate(((0.55, dict(hair="curly", hair_color="#8A6A3A", **C.casual(MILAN_R, "#4A5A6A"))), (0.8, MILAN_FAN), (1.0, MILAN_FAN),
                                    (1.0, dict(hair="side", hair_color="#B9B4A8", glasses=True, **C.casual(MILAN_R, "#4A5A6A"))))):
        ch = char(c, sh, 360 + k * 340, 1000, s_, look, face=1, pose="celebrate" if k % 2 else "rest", mouth="grin", t0=t0, t1=t1, seed=112 + k)
        ch.enter(t0 + 0.1 + k * 0.25, "up", 0.45, dist=400)
    label(c, sh, W(c, "entire lives", t0) - 0.1, "A LIFETIME OF INVESTING", 960, 200, "tag", 40)
    c.item(sh, Y.signboard("FINANCIAL RETURN: €0", 520, WHITE, INK, 38), 1500, 380, 1, W(c, "financial return.", t0) - 0.4, "pop", rot=3)


# 969.8 "And that is precisely what makes their loyalty so valuable to the people who do."
def so_valuable(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, f'<rect x="0" y="480" width="1920" height="420" fill="#B8AE98"/>' + terrace(6, 1920, 500, (MILAN_R, "#22282C", INTER_B, ATL_R, CHE_B), seed=11), 0, 0, 1, None, bleed=True)
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 760, 280, 1.3, t0 + 0.1, "pop")
    tw = W(c, "the people who do.", t0) - 0.5
    c.item(sh, tower("THE FUNDS", 320, 520), 1600, 940, 0.8, tw - 0.3, "up")
    c.item(sh, price_tag("€€€", 180, MONEY, WHITE), 1180, 300, 1, tw, "pop", rot=-6)
