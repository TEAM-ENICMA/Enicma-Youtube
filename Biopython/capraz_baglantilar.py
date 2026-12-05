from Bio import SeqIO


def ozellik_bulma(ozellikler, id, etiketler = ["locus_tag", "gene", "old_locus_tag"]):
    for ozellik in ozellikler:
        for e in etiketler:
            for x in ozellik.qualifiers.get(e, []):
                if x == id:
                    return ozellik
    raise KeyError(id)


a_kayit = SeqIO.read("NC_002703.gb", "gb")
b_kayit = SeqIO.read("AF323668.gb", "gb")
c_kayit = SeqIO.read("NC_003212.gb", "gb")[2587879 : 2625807].reverse_complement(name = True)

from reportlab.lib.colors import (
    red,
    grey,
    orange,
    green,
    brown,
    blue,
    lightblue,
    purple
)

A_colors = (
    [red] * 5
    + [grey] * 7
    + [orange] * 2
    + [grey] * 2
    + [orange]
    + [grey] * 11
    + [green] * 4
    + [grey]
    + [green] * 2
    + [grey, green]
    + [brown] * 5
    + [blue] * 4
    + [lightblue] * 5
    + [grey, lightblue]
    + [purple] * 2
    + [grey]
)
B_colors = (
    [red] * 6
    + [grey] * 8
    + [orange] * 2
    + [grey]
    + [orange]
    + [grey] * 21
    + [green] * 5
    + [grey]
    + [brown] * 4
    + [blue] * 3
    + [lightblue] * 3
    + [grey] * 5
    + [purple] * 2
)
C_colors = (
    [grey] * 30
    + [green] * 5
    + [brown] * 4
    + [blue] * 2
    + [grey, blue]
    + [lightblue] * 2
    + [grey] * 5
    + [grey] * 8
)

A_vs_B = [
    (99, "Tuc2009_01", "int"),
    (33, "Tuc2009_03", "orf4"),
    (94, "Tuc2009_05", "orf6"),
    (100, "Tuc2009_06", "orf7"),
    (97, "Tuc2009_07", "orf8"),
    (98, "Tuc2009_08", "orf9"),
    (98, "Tuc2009_09", "orf10"),
    (100, "Tuc2009_10", "orf12"),
    (100, "Tuc2009_11", "orf13"),
    (94, "Tuc2009_12", "orf14"),
    (87, "Tuc2009_13", "orf15"),
    (94, "Tuc2009_14", "orf16"),
    (94, "Tuc2009_15", "orf17"),
    (88, "Tuc2009_17", "rusA"),
    (91, "Tuc2009_18", "orf20"),
    (93, "Tuc2009_19", "orf22"),
    (71, "Tuc2009_20", "orf23"),
    (51, "Tuc2009_22", "orf27"),
    (97, "Tuc2009_23", "orf28"),
    (88, "Tuc2009_24", "orf29"),
    (26, "Tuc2009_26", "orf38"),
    (19, "Tuc2009_46", "orf52"),
    (77, "Tuc2009_48", "orf54"),
    (91, "Tuc2009_49", "orf55"),
    (95, "Tuc2009_52", "orf60"),
]

B_vs_C = [
    (42, "orf39", "lin2581"),
    (31, "orf40", "lin2580"),
    (49, "orf41", "lin2579"),  # terL
    (54, "orf42", "lin2578"),  # portal
    (55, "orf43", "lin2577"),  # protease
    (33, "orf44", "lin2576"),  # mhp
    (51, "orf46", "lin2575"),
    (33, "orf47", "lin2574"),
    (40, "orf48", "lin2573"),
    (25, "orf49", "lin2572"),
    (50, "orf50", "lin2571"),
    (48, "orf51", "lin2570"),
    (24, "orf52", "lin2568"),
    (30, "orf53", "lin2567"),
    (28, "orf54", "lin2566"),
]

from Bio.Graphics import GenomeDiagram

isim = "Proux Fig 6"
gd_diyagram = GenomeDiagram.Diagram(isim)

max_len = 0
for kayit, renk in zip([a_kayit, b_kayit, c_kayit], [A_colors, B_colors, C_colors]):
    max_len = max(max_len, len(kayit))
    gd_iz = gd_diyagram.new_track(1, name = kayit.name, greytrack = True,
                                  start = 0, end = len(kayit))
    gd_ozellik_kumesi = gd_iz.new_set()

    i = 0
    for ozellik in kayit.features:
        if ozellik.type != "gene":
            continue
        gd_ozellik_kumesi.add_feature(
            ozellik,
            sigil = "ARROW",
            color = renk[i],
            label = True,
            name = str(i + 1),
            label_position = "start",
            label_size = 6,
            label_angle = 0
        )

        i += 1

from Bio.Graphics.GenomeDiagram import CrossLink
from reportlab.lib import colors

for kayit_x, n_iz_x, kayit_y, n_iz_y, x_vs_y in [
    (a_kayit, 3, b_kayit, 2, A_vs_B),
    (b_kayit, 2, c_kayit, 1, B_vs_C)
]:
    iz_x = gd_diyagram.tracks[n_iz_x]
    iz_y = gd_diyagram.tracks[n_iz_y]
    for skor, id_x, id_y in x_vs_y:
        ozellik_x = ozellik_bulma(kayit_x.features, id_x)
        ozellik_y = ozellik_bulma(kayit_y.features, id_y)
        renk = colors.linearlyInterpolatedColor(
            colors.white, colors.firebrick, 0, 100, skor
        )
        baglanti_xy = CrossLink(
            (iz_x, ozellik_x.location.start, ozellik_x.location.end,),
            (iz_y, ozellik_y.location.start, ozellik_y.location.end),
            renk,
            colors.lightgrey
        )

        gd_diyagram.cross_track_links.append(baglanti_xy)


gd_diyagram.draw(
    format = "linear",
    pagesize = "A4",
    fragments = 1,
    start = 0,
    end = max_len
)

gd_diyagram.write("ornek.pdf", "PDF")