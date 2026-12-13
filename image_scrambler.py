
from pathlib import Path
import sys
from PIL import Image, ImageOps

SEED = 0xACE1
COLS = 32
ROWS = 16


def permutation_table(seed, n):
    if not 1 <= seed <= 65535 or not 1 <= n <= 65535:
        raise ValueError("Seed and block count must be between 1 and 65535.")

    state = seed
    table = []

    while len(table) < n:
        bit = state & 1
        state >>= 1

        if bit:
            state ^= 0xB400

        if 1 <= state <= n:
            table.append(state - 1)

    return table


def scramble(image, seed, cols, rows, decrypt=False):
    w = image.width // cols
    h = image.height // rows

    # Divide image into blocks
    boxes = [
        (c*w, r*h, (c+1)*w, (r+1)*h)
        for r in range(rows)
        for c in range(cols)
    ]

    blocks = [image.crop(box) for box in boxes]
    table = permutation_table(seed, len(blocks))

    # Reverse swapping order for decryption
    indices = range(len(blocks))

    if decrypt:
        indices = reversed(indices)

    # Swap blocks
    for i in indices:
        j = table[i]
        blocks[i], blocks[j] = blocks[j], blocks[i]

    # Reconstruct image
    result = image.copy()

    for box, block in zip(boxes, blocks):
        result.paste(block, box)

    return result


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "original.png")
    original = Image.open(path).convert("RGB")
    width, height = original.size

    # Pad image to make all blocks equally sized
    padded = ImageOps.expand(
        original,
        (0, 0, -width % COLS, -height % ROWS)
    )

    encrypted_path = path.with_name(path.stem + "_encrypted.png")
    decrypted_path = path.with_name(path.stem + "_decrypted.png")

    # Encryption
    encrypted = scramble(padded, SEED, COLS, ROWS)
    encrypted.save(encrypted_path)

    # Decryption
    with Image.open(encrypted_path) as received:
        decrypted = scramble(
            received, SEED, COLS, ROWS, decrypt=True
        )

    decrypted = decrypted.crop((0, 0, width, height))
    decrypted.save(decrypted_path)

    # Verify that all pixels were restored
    assert original.tobytes() == decrypted.tobytes(), "Decryption failed!"

    print(f"Encrypted: {encrypted_path}")
    print(f"Decrypted: {decrypted_path}")
    print("Success! All original RGB pixels restored.")


if __name__ == "__main__":
    main()
