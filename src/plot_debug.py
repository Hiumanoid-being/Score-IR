import pdfplumber
import matplotlib.pyplot as plt

with pdfplumber.open("samples/transcription.pdf") as pdf:
    page = pdf.pages[0]

    fig, ax = plt.subplots()

    # Draw staff lines
    for line in page.lines:
        ax.plot(
            [line["x0"], line["x1"]],
            [page.height - line["y0"], page.height - line["y1"]]
        )

    # Draw glyph centers
    for char in page.chars:
        ax.scatter(
            char["x0"],
            page.height - char["top"],
            s=10
        )
    
    ax.set_aspect("equal")
    plt.show()
