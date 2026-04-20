#!/usr/bin/env bash

set -euo pipefail

bump="${1:-patch}"

case "$bump" in
  patch|minor|major)
    ;;
  *)
    echo "Usage: $0 [patch|minor|major]" >&2
    exit 1
    ;;
esac

echo "Bumping version: $bump"
uv version --bump "$bump"

echo "Running tests"
uv run --with pytest pytest

echo "Building distributions"
uv build

echo "Publishing to PyPI"
uv publish

