# LFSR Image Scrambler

A simple Python implementation of image scrambling using a
Linear Feedback Shift Register (LFSR). The image is divided
into blocks, shuffled using a seed, and restored by reversing
the swaps.

## Installation

pip install pillow

## Usage

python image_scrambler.py image.jpg

The script generates:
- `image_encrypted.png`
- `image_decrypted.png`

It verifies that all original RGB pixels are restored.

## Configuration

Edit the constants in `image_scrambler.py`:

- `SEED = 0xACE1` — LFSR seed (1–65535).
- `COLS = 4` — number of block columns.
- `ROWS = 3` — number of block rows.

**Note:** This is visual scrambling for educational purposes,
not secure cryptographic encryption.