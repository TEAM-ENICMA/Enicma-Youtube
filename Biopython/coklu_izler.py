from Bio import SeqIO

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

gd_diyagram.draw(
    format = "linear",
    pagesize = "A4",
    fragments = 1,
    start = 0,
    end = max_len
)

gd_diyagram.write("ornek.pdf", "PDF")