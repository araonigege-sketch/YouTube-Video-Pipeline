# Episode 7: label fix (owner, 2026-12-31: "I can't honestly use it as it is")
Wait for the owner's go-ahead: another video is uploaded first and must already follow the new rules.
The engine already places labels in the bottom left corner (`LB`, `LWMAX` in `film/kit.js`). Still to do: remove 60 of the 73 labels, redraw every section that holds a label, join, compress, deliver.

**Keep (13):** Mithras (1:31) · Alexamenos graffiti (2:57) · Judaism (3:05) · Ministrae (5:45) · Superstitio (6:09) · Papyrus 46 (8:35) · 40% per decade (10:24) · Celsus (11:50) · the slave collar (13:21) · Julian "the Apostate" (16:10) · Soli Invicto Comiti (22:48) · Saint Peter's, the later church (23:57) · Acts 5:34–39 (32:03)

**Remove:** all others. They name a museum object, or repeat what Olumide says in the same breath (Pax deorum, Tertullian, Perpetua, Maxentius, Ambrose, Gamaliel and so on).
Shorten what stays to seven words of meaning or fewer. Then run `python3 tools/labels.py`.
