import pdfplumber

with pdfplumber.open("samples/transcription.pdf") as pdf:
    page = pdf.pages[0]

    print("Page size:", page.width, page.height)

    # Extract vector objects
    for obj in page.objects["char"]:
        print(obj["text"], obj["x0"], obj["top"])

    # Extract lines
    for line in page.lines:
        print("LINE:", line)
