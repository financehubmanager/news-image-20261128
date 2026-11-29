# FIX REPORT — news-image-20261128 (submit round 1 -> round 2)

## Cacat
Submit round 1 (submission 01a226a1-42cf-727e-9808-f62c6d874c5d, commit
40b7884a) DITOLAK server: check `run_completes` FAIL — "the program
exited with code 1" pada dev-phase grade run.

## Diagnosis (parent, direproduksi setia)
`main.py` memanggil `os.chmod(out_dir, 0o755)` pada direktori output
grader (`/output`). Grader menjalankan program sebagai uid 65534
sementara `/output` bukan milik uid itu — chmod direktori melempar
`PermissionError: [Errno 1] Operation not permitted`, program exit 1
meskipun `entry.png` sudah berhasil disalin.

Reproduksi lokal (persis grader: `python3 -P -s`, cwd `/`, user
`nobody` uid 65534, `/bot` read-only 0444/0555, `/output` 0777 milik
root):
- SEBELUM fix: exit=1, traceback `PermissionError` di
  `os.chmod(out_dir, 0o755)` (file entry.png tetap tersalin).
- SESUDAH fix: exit=0, `entry.png` 127.763 byte, sha256 `eb4c147c…`
  identik dengan entry.png repo.

## Perbaikan
`main.py`: hapus baris `os.chmod(out_dir, 0o755)`. `os.chmod(out,
0o644)` pada FILE dipertahankan (file dibuat oleh program sendiri,
chmod selalu berhasil, dan dibutuhkan agar kolektor output user lain
bisa membaca). `entry.png` tidak berubah (byte-identik).

## Catatan terkait
- `news-image-20261126` / `20261127` tidak punya baris chmod sama
  sekali — itulah sebabnya keduanya lolos grade.
- `news-image-20261129` (HOLD, refresh pagi 30 Nov) punya pola chmod
  yang sama (`main.py:24-25`) — WAJIB dihapus saat refresh sebelum
  submit.
