#!/bin/sh
set -eu

usage() {
  echo "Usage: $0 SOURCE_DIR OUTPUT_DIR" >&2
  exit 2
}

[ "$#" -eq 2 ] || usage

SOURCE_DIR=$(CDPATH= cd -- "$1" && pwd)
OUTPUT_PARENT=$(dirname -- "$2")
OUTPUT_NAME=$(basename -- "$2")
mkdir -p "$OUTPUT_PARENT"
OUTPUT_PARENT=$(CDPATH= cd -- "$OUTPUT_PARENT" && pwd)
OUTPUT_DIR="$OUTPUT_PARENT/$OUTPUT_NAME"

if [ -e "$OUTPUT_DIR" ]; then
  echo "Output directory already exists: $OUTPUT_DIR" >&2
  exit 1
fi

mkdir -p "$OUTPUT_DIR"

copy_file() {
  relative_path=$1
  source_path="$SOURCE_DIR/$relative_path"
  output_path="$OUTPUT_DIR/$relative_path"

  if [ ! -f "$source_path" ]; then
    echo "Required public file is missing: $relative_path" >&2
    exit 1
  fi

  mkdir -p "$(dirname -- "$output_path")"
  cp "$source_path" "$output_path"
}

copy_file .codex-plugin/plugin.json
copy_file .github/CODEOWNERS
copy_file .github/PULL_REQUEST_TEMPLATE.md
copy_file .github/ISSUE_TEMPLATE/bug_report.md
copy_file .github/ISSUE_TEMPLATE/feature_request.md
copy_file .gitignore
copy_file CHANGELOG.md
copy_file CODE_OF_CONDUCT.md
copy_file CONTRIBUTING.md
copy_file LICENSE
copy_file README.md
copy_file SECURITY.md
copy_file docs/COMPATIBILITY.md
copy_file docs/DEVELOPMENT_REPORT.md
copy_file docs/MARKETPLACE_EXAMPLE.md
copy_file docs/PUBLIC_VERIFICATION.md
copy_file docs/RELEASE_PROCESS.md
copy_file examples/marketplace.json
copy_file knowledge/ACTIVE_OPERATING_MODEL.md
copy_file knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md
copy_file scripts/build-public-release.sh
copy_file scripts/verify-public-release.sh

for skill_file in "$SOURCE_DIR"/skills/*/SKILL.md; do
  [ -f "$skill_file" ] || continue
  relative_path=${skill_file#"$SOURCE_DIR"/}
  copy_file "$relative_path"
done

for template_file in "$SOURCE_DIR"/templates/.sakura/*.md; do
  [ -f "$template_file" ] || continue
  relative_path=${template_file#"$SOURCE_DIR"/}
  copy_file "$relative_path"
done

sh "$OUTPUT_DIR/scripts/verify-public-release.sh" "$OUTPUT_DIR"
echo "Public release tree created at $OUTPUT_DIR"
