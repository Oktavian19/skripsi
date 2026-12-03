#!/usr/bin/env bash
# ==============================================================================
# Skrip Kompilasi Proposal Skripsi Versi Verifikasi Pribadi
# Mengaktifkan kotak detail sumber PDF (halaman, baris, kutipan asli)
# ke output/proposal_skripsi_verifikasi.pdf TANPA mengubah output/proposal_skripsi.pdf.
# ==============================================================================

set -euo pipefail

GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m'

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

BUILD_DIR="build"
OUTPUT_DIR="output"
JOB_NAME="proposal_skripsi_verifikasi"
OUTPUT_PATH="$OUTPUT_DIR/${JOB_NAME}.pdf"

echo -e "${BLUE}=== Memulai Pembuatan PDF Verifikasi Pribadi ===${NC}"

if [ -x ".venv/bin/python" ]; then
    echo -e "${BLUE}Menyinkronkan PDF manual dari references/pdfs/raw/manual_download/...${NC}"
    .venv/bin/python scripts/fetch_pdfs.py --local-only
    echo -e "${BLUE}Memperbarui indeks halaman-baris & anotasi PDF...${NC}"
    .venv/bin/python scripts/verify_citations.py
else
    echo -e "${RED}[ERROR] .venv/bin/python tidak ditemukan.${NC}"
    exit 1
fi

mkdir -p "$BUILD_DIR" "$OUTPUT_DIR"

echo -e "${BLUE}Mengompilasi LaTeX mode verifikasi (XeLaTeX + Biber)...${NC}"
xelatex -interaction=nonstopmode -halt-on-error \
    -output-directory="$BUILD_DIR" \
    -jobname="$JOB_NAME" \
    "\def\enableverifynotes{1}\input{main.tex}"

biber --input-directory="$BUILD_DIR" --output-directory="$BUILD_DIR" "$JOB_NAME"

xelatex -interaction=nonstopmode -halt-on-error \
    -output-directory="$BUILD_DIR" \
    -jobname="$JOB_NAME" \
    "\def\enableverifynotes{1}\input{main.tex}"

xelatex -interaction=nonstopmode -halt-on-error \
    -output-directory="$BUILD_DIR" \
    -jobname="$JOB_NAME" \
    "\def\enableverifynotes{1}\input{main.tex}"

cp -f "$BUILD_DIR/${JOB_NAME}.pdf" "$OUTPUT_PATH"

echo -e "${GREEN}[SUKSES] PDF verifikasi pribadi berhasil dibuat:${NC}"
echo -e "  -> ${GREEN}$OUTPUT_PATH${NC}"
echo -e "${BLUE}Ukuran file: $(du -h "$OUTPUT_PATH" | cut -f1)${NC}"
