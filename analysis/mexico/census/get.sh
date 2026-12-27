set -eu
cd "$(dirname "$0")"
base=https://www.inegi.org.mx/contenidos/programas/ccpv/1995
for name in fd_encuesta_cpv1995 catalogos_cpv1995; do
curl -fsSL --retry 2 "$base/doc/$name.pdf" -o "$name.pdf"
pdftotext -layout "$name.pdf" "$name.txt"
done
seq -w 1 32 | xargs -P 4 -I@ curl --retry 2 -fsSL "$base/microdatos/cpv95_@_dbf.zip" -o @.zip
shasum -a 256 ??.zip *.pdf > SHA256SUMS
