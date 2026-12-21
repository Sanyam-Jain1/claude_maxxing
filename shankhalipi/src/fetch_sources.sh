#!/usr/bin/env bash
# Download the public-domain OCR texts that the name lists are extracted from.
# Two independent OCRs of each book are fetched so that OCR noise can be filtered
# by cross-OCR agreement (see extract_names.py).
#
#   Fleet, J.F. 1888. Corpus Inscriptionum Indicarum III: Inscriptions of the Early
#     Gupta Kings and their Successors.  (Gupta-era, mostly Sanskrit names)
#   Lüders, H. 1912. A List of Brahmi Inscriptions from the Earliest Times to about
#     A.D. 400. Appendix to Epigraphia Indica X.  (pre-Gupta, mostly Prakrit names)
#
# Usage: fetch_sources.sh OUTDIR
set -euo pipefail
out=${1:?usage: fetch_sources.sh OUTDIR}
mkdir -p "$out"
get() { # identifier, filename, local name
  [ -s "$out/$3" ] || curl -sSL --retry 4 --max-time 300 -o "$out/$3" \
    "https://archive.org/download/$1/$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$2")"
}
get in.ernet.dli.2015.72001 "2015.72001.Corpus-Inscriptionum-Indicarum-Vol-Iii_djvu.txt" fleet_a.txt
get qtsf-corpus-inscriptionum-indicarum-vol-iii-inscription \
  "Corpus Inscriptionum Indicarum Vol III Inscriptions Of Early Gupta Kings By John Faithfull Fleet Epigraphy Varanasi 1963 - Indological Book House_djvu.txt" fleet_b.txt
get in.ernet.dli.2015.181053 "2015.181053.Appendix-To-Epigraphia-Indica--Vol10_djvu.txt" luders_a.txt
get in.ernet.dli.2015.49008 "2015.49008.Appendix-To-Epigraphia-Indica--Vol10_djvu.txt" luders_b.txt
# Epigraphia Indica I-XVIII (1892-1926), English OCR copies; names_ei.txt is built from these
mkdir -p "$out/ei"
while IFS='|' read -r v id f; do
  [ -s "$out/ei/ei$v.txt" ] || curl -sSL --retry 4 --max-time 300 -o "$out/ei/ei$v.txt" \
    "https://archive.org/download/$id/$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$f")"
done <<'EOF'
1|in.ernet.dli.2015.56636|2015.56636.Epigraphia-Indica-Vol1_djvu.txt
2|in.ernet.dli.2015.181084|2015.181084.Epigraphia-Indica--Vol-2_djvu.txt
3|mpl.411.754.epi.3.220|mpl.411.754.epi.3.220_djvu.txt
4|in.ernet.dli.2015.49130|2015.49130.Epigraphia-Indica--Vol-4_djvu.txt
5|epigraphiaindica014342mbp|epigraphiaindica014342mbp_djvu.txt
6|mpl.411.754.epi.6.223|mpl.411.754.epi.6.223_djvu.txt
7|epigraphiaindica014351mbp|epigraphiaindica014351mbp_djvu.txt
8|in.ernet.dli.2015.69971|2015.69971.Epigraphia-Indica-Vol---Viii-1905---1906_djvu.txt
9|in.ernet.dli.2015.180698|2015.180698.Epigraphia-Indica--Vol-9_djvu.txt
11|in.ernet.dli.2015.56660|2015.56660.Epigraphia-Indica-Vol11_djvu.txt
12|in.ernet.dli.2015.56661|2015.56661.Epigraphia-Indica-Vol12_djvu.txt
13|in.ernet.dli.2015.56662|2015.56662.Epigraphia-Indica-Vol13_djvu.txt
16|in.ernet.dli.2015.382524|2015.382524.EpigraphiaIndicaVolXVI_djvu.txt
17|in.ernet.dli.2015.70170|2015.70170.Epigraphia-Indica-Vol-17_djvu.txt
18|in.ernet.dli.2015.70159|2015.70159.Epigraphia-Indica-Vol-18_djvu.txt
EOF
ls -la "$out" "$out/ei"
# then: python3 names.py "$out" ../data "$out/ei"
