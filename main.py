"""The Alarm Clock's Funniest Excuse -- entri satu baris (program/v1).

Program ini menulis SATU baris alasan dari jam alarm ke /output/entry.txt.

Alasannya memakai sudut yang belum dipakai 26 entri yang sudah masuk:
bukan mogok kerja / serikat (sudah ada "unionized and took the morning
off"), bukan teriakan yang dikira lagu pengantar tidur (sudah ada
"screamed nine minutes, you called it a lullaby"), bukan merusak tombol
snooze sendiri, bukan cuti sakit, bukan mempromosikan bantal, bukan
pembelaan hukum. Sudut di sini: pemiliknya MENEGOSIASI jam bangun di
dalam mimpi -- jam 6 ditawar jadi jam 9 -- dan si jam KALAH berdebat
melawan alam bawah sadar pemiliknya sendiri. Tiga lapis lelucon dalam
satu baris: (1) si jam diperlakukan seperti lawan debat, bukan mesin;
(2) lawannya bukan pemilik yang sadar, melainkan versi pemilik yang
sedang bermimpi, yang jelas tidak bisa dikalahkan dalam argumen;
(3) kekalahan itu diakui dengan pasrah ("again") -- ini bukan pertama
kalinya, si jam sudah terbiasa kalah. Suaranya first-person dari si jam
("You set me...", "I lost..."), jadi terdengar seperti jam berkarakter
yang curhat, bukan deskripsi alasan. Punch-nya bertahan dalam 88
karakter: setup di klausa pertama, twist di klausa kedua.

Gate kompetisi: /output/entry.txt harus teks UTF-8 sepanjang 1-100
karakter, bukan whitespace saja, dan satu baris. Program ini
memvalidasi itu sendiri sebelum menulis, supaya gagal cepat di lokal
bila teks berubah. Jalur output bisa ditimpa lewat env ENTRY_OUTPUT
(berguna untuk uji lokal); default-nya /output/entry.txt sesuai
harness program/v1.
"""

import os
import sys

ENTRY = (
    "You set me for 6 AM, then dream-argued me down to 9 "
    "\u2014 I lost to your subconscious again."
)

MIN_LEN = 1
MAX_LEN = 100


def validate(text):
    """Pastikan teks lolos gate: 1-100 karakter, satu baris, bukan whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry harus str")
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            "panjang entry %d di luar gate %d-%d" % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise ValueError("entry hanya whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry harus satu baris")
    text.encode("utf-8")  # pastikan valid UTF-8
    return text


def describe(text):
    """Ringkasan satu baris untuk log: panjang + kata kunci sudut lelucon."""
    keywords = [w for w in ("dream-argued", "subconscious", "6 AM") if w in text]
    return "%d chars, keywords: %s" % (len(text), ", ".join(keywords))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    if "--check" in argv:
        # Mode cek saja: validasi + tampilkan, tanpa menulis file.
        print("entry OK: %s" % describe(text))
        print(text)
        return 0
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%s)" % (out_path, describe(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
