Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download these free archive photos and old newsreels from Wikimedia Commons for my YouTube channel "By Design With Joe"
(episode: Rotterdam) into my Google Drive folder "By Design With Joe/ep10-rotterdam/archive". Find where Google Drive for
desktop syncs on this PC (usually `G:\My Drive`) and create the "archive" subfolder.

Rules
1. One file at a time, about 5 seconds apart, with curl and the User-Agent "documentary-research/1.0". If the site answers
   429, wait as long as its retry-after header says, then carry on.
2. Save each file under the short name given first on its line, keeping the original extension (jpg, webm, ogv).
3. For every file read its licence on the Commons page. Keep only CC0, Public domain, CC BY or CC BY-SA. Skip anything else.
4. Write "credits.csv" in the same folder: name, Commons page link, author, date, licence.

A. Photos (open the page, download the original full-size file):
port_1945a https://commons.wikimedia.org/wiki/File:Vernielingen_Rotterdamse_haven,_Bestanddeelnr_900-9144.jpg
port_1945b https://commons.wikimedia.org/wiki/File:Beeld_van_de_verwoestingen_in_de_haven_van_Rotterdam_na_de_bevrijding,_Bestanddeelnr_041-0119.jpg
port_repair https://commons.wikimedia.org/wiki/File:Herstelwerkzaamheden_aan_de_verwoeste_kademuren_van_Rotterdam,_Bestanddeelnr_038-0103.jpg
port_repair2 https://commons.wikimedia.org/wiki/File:Rotterdam,_reportage_van_de_oplevering_in_het_havenbedrijf._Op_de_terreinen_van_,_Bestanddeelnr_900-9004.jpg
port_1946 https://commons.wikimedia.org/wiki/File:Het_lossen_van_sinaasappelkisten_in_de_haven_van_Rotterdam,_NG-2004-40-153.jpg
port_timber https://commons.wikimedia.org/wiki/File:Noorse_houtschepen_te_Rotterdam,_Bestanddeelnr_901-0750.jpg
mv2_air https://commons.wikimedia.org/wiki/File:Slufter,_Tweede_Maasvlakte,_Harbour_expansion,_Rotterdam,_NL.jpg
mv_air1 https://commons.wikimedia.org/wiki/File:Maasvlakte_-_luchtfoto_20191024-02.jpg
mv2_apm https://commons.wikimedia.org/wiki/File:APM_terminal_-_Prinses_Amaliahaven_-_Maasvlakte_2_-_Port_of_Rotterdam_(23586020385).jpg

B. Newsreels (direct file links):
europoort60 https://upload.wikimedia.org/wikipedia/commons/0/09/De_Europoort_groeit-513778.ogv
tanker68 https://upload.wikimedia.org/wikipedia/commons/4/4c/Aankomst_grote_tanker-512100.ogv
nelutina https://upload.wikimedia.org/wikipedia/commons/5/54/De_supertankboot_%27%27Nelutina%27%27_arriveert_in_de_Rotterdamse_haven-508199.ogv
pernis50 https://upload.wikimedia.org/wikipedia/commons/4/4a/Transport_van_een_fractioneerkolom_van_Breda_naar_Pernis-507015.ogv
europoort67 https://upload.wikimedia.org/wikipedia/commons/a/a9/Europoort_Weeknummer_67-04_-_Open_Beelden_-_31752.ogv
waterweg60 https://upload.wikimedia.org/wikipedia/commons/2/21/Europoort_met_Nieuwe_Waterweg_verbonden_Weeknummer_60-36_-_Open_Beelden_-_31260.ogv
opbouwdag63 https://upload.wikimedia.org/wikipedia/commons/b/b9/Opbouwdag_1963_Weeknummer_63-21_-_Open_Beelden_-_31508.ogv
havendag65 https://upload.wikimedia.org/wikipedia/commons/d/db/Havendag_Weeknummer_65-40_-_Open_Beelden_-_31668.ogv
mv2open https://upload.wikimedia.org/wikipedia/commons/d/da/Opening_Maasvlakte_2_door_minister_IenM.webm
mv2wind https://upload.wikimedia.org/wikipedia/commons/4/42/Windturbines_Maasvlakte_2_-_4.webm

C. Photos to find: search Wikimedia Commons, choose the clearest large landscape photo (1500 px or wider) and save it:
fairland      the container ship "Fairland" of Sea-Land in Rotterdam, May 1966 (Nationaal Archief / Anefo)
fairland2     another photo of the Fairland or its containers being unloaded in Rotterdam, 1966
ect_old       ECT or the container terminal in Rotterdam's Eemhaven, 1967-1975
mayor         Gerard van Walsum, mayor of Rotterdam 1952-1965 (a clear portrait)
maasvlakte1   the first Maasvlakte being built or seen from the air, 1968-1975
kuip          De Kuip, the Feyenoord stadium in Rotterdam, from the air
kuip2         De Kuip full of spectators
pernis        the Shell refinery at Pernis, seen from the air or across the water
basf          the BASF plant at Ludwigshafen from the air, with the Rhine
basf2         the BASF plant at Ludwigshafen seen from the Rhine
wpc           the World Port Center in Rotterdam (the Port Authority's office)

D. Also check the "ep10-rotterdam" folder for these two YouTube clips from the first list. If either is missing, download it
   the same way as before (yt-dlp, MP4, up to 1440p, only if the licence says Creative Commons Attribution):
https://www.youtube.com/watch?v=WHNOzMssfGA
https://www.youtube.com/watch?v=yU1MYCDVygs

When finished, wait until Drive has uploaded everything, then show me a table: name, size, licence, and anything skipped.
