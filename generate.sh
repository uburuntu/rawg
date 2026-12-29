#!/usr/bin/env bash
set -euo pipefail

# The published schema omits manual API fixes. Generate a comparison tree
# without overwriting the working client, documentation or tests.
cd "$(dirname "$0")"
output=$(mktemp -d "${TMPDIR:-/tmp}/rawg-openapi.XXXXXXXX")
echo "Generating reference files in $output"
openapi-generator-cli generate \
  --input-spec 'https://api.rawg.io/docs/?format=openapi' \
  --generator-name python-legacy --config generate-config.yml \
  --http-user-agent "https://github.com/uburuntu/rawg" \
  --git-host github.com --git-user-id uburuntu --git-repo-id rawg \
  --output "$output"
