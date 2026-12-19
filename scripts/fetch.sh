#!/bin/sh
# Download the Federal Reserve's H.6 money stock release (whole release, SDMX XML in a zip) into archive/raw/
# (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
curl -sSfL -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" \
  -o archive/raw/h6.zip "https://www.federalreserve.gov/datadownload/Output.aspx?rel=H6&filetype=zip"
