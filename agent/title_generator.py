def generate_title(chunk):
    words = chunk.split()[:4]
    title = " ".join(words).title()
    return title