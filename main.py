#!/usr/bin/env python3
"""One Perfect Dish: Nasi Liwet Solo.

Writes a single concrete Indonesian recipe to entry.txt.
"""

import os

RECIPE = """Nasi Liwet Solo — nasi gurih santan khas Solo, untuk 4 porsi.

Bahan: 400 g beras, 500 ml santan encer, 2 lembar daun salam, 2 batang serai (memarkan), 3 siung bawang merah (iris), 2 siung bawang putih (iris), 1 sdt garam, 1 sdt gula, 2 sdm minyak. Pelengkap: 200 g ayam suwir, 2 butir telur rebus, bawang goreng, sambal, kerupuk.

Cara: 1. Tumis bawang merah dan bawang putih sampai harum, masukkan serai dan daun salam. 2. Cuci beras, masukkan ke rice cooker bersama santan, tumisan, garam dan gula; aduk rata. 3. Masak sampai matang dan santan terserap, diamkan 10 menit supaya tanak, lalu aduk perlahan agar nasi tidak menggumpal. 4. Sajikan hangat dengan ayam suwir, telur rebus, bawang goreng dan sambal.

Nasi pulen beraroma santan dan serai, gurih lembut — sekali suap, langsung terasa Solo di rumahmu."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
