#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for source in final-review quick-reference mistakes-and-distinctions course-map; do
  tectonic --only-cached "$source.tex"
done
