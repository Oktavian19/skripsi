#!/usr/bin/env bash
# ==============================================================================
# Skrip Otomatisasi Kompilasi Proposal Skripsi LaTeX ke PDF
# Menggunakan XeLaTeX + Biber (biblatex-apa)
# ==============================================================================

set -euo pipefail

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

MAIN_TEX="main.tex"
BUILD_DIR="build"
OUTPUT_DIR="output"
DEFAULT_OUTPUT_NAME="proposal_skripsi.pdf"

OUTPUT_NAME="${1:-$DEFAULT_OUTPUT_NAME}"
OUTPUT_PATH="$OUTPUT_DIR/$OUTPUT_NAME"

echo -e "${BLUE}=== Memulai Kompilasi LaTeX ke PDF ===${NC}"

if [ ! -f "$MAIN_TEX" ]; then
    echo -e "${RED}[ERROR] Berkas $MAIN_TEX tidak ditemukan.${NC}"
    exit 1
fi

for cmd in xelatex biber; do
    if ! command -v "$cmd" &> /dev/null; then
        echo -e "${RED}[ERROR] Perintah '$cmd' tidak ditemukan pada sistem.${NC}"
        echo "Untuk CachyOS / Arch Linux, pasang paket TeX Live terlebih dahulu:"
        echo "  sudo pacman -S texlive-xetex texlive-latexrecommended texlive-latexextra texlive-bibtexextra texlive-langother texlive-fontsrecommended texlive-binextra biber"
        exit 1
    fi
done

mkdir -p "$BUILD_DIR" "$OUTPUT_DIR"

if command -v latexmk &> /dev/null; then
    echo -e "${BLUE}Menjalankan latexmk (XeLaTeX + Biber)...${NC}"
    latexmk -xelatex \
        -interaction=nonstopmode \
        -halt-on-error \
        -outdir="$BUILD_DIR" \
        "$MAIN_TEX"
else
    echo -e "${YELLOW}[INFO] latexmk tidak ditemukan; menjalankan xelatex -> biber -> xelatex (2x)...${NC}"
    xelatex -interaction=nonstopmode -halt-on-error -output-directory="$BUILD_DIR" "$MAIN_TEX"
    biber --input-directory="$BUILD_DIR" --output-directory="$BUILD_DIR" main
    xelatex -interaction=nonstopmode -halt-on-error -output-directory="$BUILD_DIR" "$MAIN_TEX"
    xelatex -interaction=nonstopmode -halt-on-error -output-directory="$BUILD_DIR" "$MAIN_TEX"
fi

cp -f "$BUILD_DIR/main.pdf" "$OUTPUT_PATH"

echo -e "${GREEN}[SUKSES] PDF berhasil dikompilasi ke:${NC}"
echo -e "  -> ${GREEN}$OUTPUT_PATH${NC}"
echo -e "${BLUE}Ukuran file: $(du -h "$OUTPUT_PATH" | cut -f1)${NC}"
