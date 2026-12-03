# Kenapa entri ini menang: garansi refund ganda kalau sehelai rambut saja
# tumbuh lagi sebelum Natal — keyakinan penjual yang justru membuktikan
# kebotakan pembeli, karena jaminannya mustahil diklaim.
import os

ENTRY = "Sir, this $3 comb comes with a guarantee: if even one hair grows back by Christmas, I'll refund you double — that's how sure I am about your scalp."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
