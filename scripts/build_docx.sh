#!/usr/bin/env bash
# ==============================================================================
# Skrip Otomatisasi Kompilasi Markdown ke Word (.docx)
# Menggunakan Pandoc, Citations/CSL, dan Word Reference Template
# ==============================================================================

set -euo pipefail

# Warna terminal untuk notifikasi
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Direktori dasar repositori (pindah ke root direktori proyek)
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo -e "${BLUE}=== Memulai Proses Kompilasi Dokumen Skripsi ===${NC}"

# Periksa ketersediaan perintah pandoc
if ! command -v pandoc &> /dev/null; then
    echo -e "${RED}[ERROR] Pandoc tidak ditemukan pada sistem.${NC}"
    echo "Silakan install Pandoc terlebih dahulu (contoh: sudo apt install pandoc)."
    exit 1
fi

# Konfigurasi Path
DRAFTS_DIR="drafts"
BIB_FILE="references/references.bib"
CSL_FILE="references/apa.csl"
TEMPLATE_DOCX="docx_dist/template_kampus.docx"
OUTPUT_DIR="docx_dist/output"
DEFAULT_OUTPUT_NAME="skripsi_lengkap.docx"

# Tentukan nama file output (dapat menggunakan argumen pertama jika disediakan)
OUTPUT_NAME="${1:-$DEFAULT_OUTPUT_NAME}"
OUTPUT_PATH="$OUTPUT_DIR/$OUTPUT_NAME"

# Pastikan folder output tersedia
mkdir -p "$OUTPUT_DIR"

# Periksa template Word
if [ ! -f "$TEMPLATE_DOCX" ]; then
    echo -e "${YELLOW}[WARNING] Template $TEMPLATE_DOCX tidak ditemukan. Menggunakan default Pandoc.${NC}"
    REF_ARG=()
else
    REF_ARG=("--reference-doc=$TEMPLATE_DOCX")
fi

# Kumpulkan file draf Markdown berurutan (01 s.d. 06 dst.)
mapfile -t INPUT_FILES < <(find "$DRAFTS_DIR" -maxdepth 1 -name "*.md" | sort)

if [ ${#INPUT_FILES[@]} -eq 0 ]; then
    echo -e "${RED}[ERROR] Tidak ada file Markdown ditemukan di folder $DRAFTS_DIR/${NC}"
    exit 1
fi

echo -e "Menemukan ${#INPUT_FILES[@]} file draf:"
for f in "${INPUT_FILES[@]}"; do
    echo "  - $f"
done

# Siapkan argumen sitasi jika references.bib ada
PANDOC_ARGS=(
    "--resource-path=.:drafts:figures"
    "--citeproc"
)

if [ -f "$BIB_FILE" ]; then
    PANDOC_ARGS+=("--bibliography=$BIB_FILE")
fi

if [ -f "$CSL_FILE" ]; then
    PANDOC_ARGS+=("--csl=$CSL_FILE")
fi

if [ ${#REF_ARG[@]} -gt 0 ]; then
    PANDOC_ARGS+=("${REF_ARG[@]}")
fi

echo -e "${BLUE}Menjalankan Pandoc...${NC}"

pandoc "${PANDOC_ARGS[@]}" \
    -o "$OUTPUT_PATH" \
    "${INPUT_FILES[@]}"

echo -e "${GREEN}[SUKSES] Dokumen berhasil dikompilasi ke:${NC}"
echo -e "  -> ${GREEN}$OUTPUT_PATH${NC}"
echo -e "${BLUE}Ukuran file: $(du -h "$OUTPUT_PATH" | cut -f1)${NC}"
