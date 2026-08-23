def fixed_chunk(text, chunk_size=200, overlap=50):
    words = text.split()
    for i in range(0, len(words), chunk_size - overlap):
        yield ' '.join(words[i:i + chunk_size])
