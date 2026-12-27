set -eu
cd "$(dirname "$0")"
base=https://www.inegi.org.mx/contenidos/programas/ccpv/2000
curl -fsSL --retry 2 "$base/doc/fd_muestra_censal_2000_pdf.zip" -o docs.zip
seq -w 1 32 | xargs -P 4 -I@ curl --retry 2 -fsSL "$base/microdatos/muestra/cgpv2000_@_dbf.zip" -o @.zip
shasum -a 256 *.zip > SHA256SUMS
