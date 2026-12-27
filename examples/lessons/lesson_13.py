def chunk(words, size, overlap):
    if not 0 <= overlap < size:
        raise ValueError("invalid overlap")
    for start in range(0, len(words), size-overlap):
        yield words[start:start+size]
        if start + size >= len(words):
            break

words = "access reset requires manager approval for privileged roles".split()
chunks = list(chunk(words, 4, 2))
print(chunks)
assert any("manager" in c and "approval" in c for c in chunks)
assert len(chunks) == 3
