#!/bin/sh
set -eu

ROOT_DIR=${1:-.}
ROOT_DIR=$(CDPATH= cd -- "$ROOT_DIR" && pwd)

test -f "$ROOT_DIR/.codex-plugin/plugin.json"
test -f "$ROOT_DIR/README.md"
test -f "$ROOT_DIR/CHANGELOG.md"
test -f "$ROOT_DIR/CONTRIBUTING.md"
test -f "$ROOT_DIR/SECURITY.md"
test -f "$ROOT_DIR/LICENSE"
test ! -e "$ROOT_DIR/evals"
test ! -e "$ROOT_DIR/archive"
test ! -e "$ROOT_DIR/.sakura"

node - "$ROOT_DIR" <<'NODE'
const fs = require("fs");
const path = require("path");

const root = path.resolve(process.argv[2]);
const errors = [];
const required = [
  ".codex-plugin/plugin.json",
  ".github/CODEOWNERS",
  ".github/PULL_REQUEST_TEMPLATE.md",
  ".github/ISSUE_TEMPLATE/bug_report.md",
  ".github/ISSUE_TEMPLATE/feature_request.md",
  ".gitignore",
  "CHANGELOG.md",
  "CODE_OF_CONDUCT.md",
  "CONTRIBUTING.md",
  "LICENSE",
  "README.md",
  "SECURITY.md",
  "docs/COMPATIBILITY.md",
  "docs/DEVELOPMENT_REPORT.md",
  "docs/MARKETPLACE_EXAMPLE.md",
  "docs/PUBLIC_VERIFICATION.md",
  "docs/RELEASE_PROCESS.md",
  "examples/marketplace.json",
  "knowledge/ACTIVE_OPERATING_MODEL.md",
  "knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md",
  "scripts/build-public-release.sh",
  "scripts/verify-public-release.sh",
];

function exists(relativePath) {
  return fs.existsSync(path.join(root, relativePath));
}

for (const relativePath of required) {
  if (!exists(relativePath)) errors.push(`missing required file: ${relativePath}`);
}

const manifest = JSON.parse(fs.readFileSync(path.join(root, ".codex-plugin/plugin.json"), "utf8"));
if (manifest.name !== "sakura-dev") errors.push("manifest name must be sakura-dev");
if (!/^0\.100\.\d+\+codex\.\d{14}$/.test(manifest.version)) {
  errors.push("manifest version must use the expected machine-version format");
}

const displayVersion = manifest.version.split("+")[0];
const readme = fs.readFileSync(path.join(root, "README.md"), "utf8");
const report = fs.readFileSync(path.join(root, "docs/DEVELOPMENT_REPORT.md"), "utf8");
const changelog = fs.readFileSync(path.join(root, "CHANGELOG.md"), "utf8");
const marketplace = JSON.parse(fs.readFileSync(path.join(root, "examples/marketplace.json"), "utf8"));
if (!readme.includes(`当前用户显示版本：\`${displayVersion}\``)) {
  errors.push("README display version does not match manifest");
}
if (!report.includes(`报告版本：\`${displayVersion}\``)) {
  errors.push("development report version does not match manifest");
}
if (!changelog.includes(`## [${displayVersion}]`)) {
  errors.push("CHANGELOG does not contain the current display version");
}
const marketplaceSource = marketplace.plugins?.[0]?.source;
if (!marketplaceSource || marketplaceSource.source !== "url"
    || marketplaceSource.url !== "https://github.com/v20227/using-sakura-dev.git"
    || marketplaceSource.ref !== `v${displayVersion}`) {
  errors.push("marketplace example does not point to the current public release tag");
}

const skillRoot = path.join(root, "skills");
const skillDirs = fs.readdirSync(skillRoot, { withFileTypes: true })
  .filter((entry) => entry.isDirectory())
  .map((entry) => entry.name)
  .sort();
if (skillDirs.length !== 12) errors.push(`expected 12 skills, found ${skillDirs.length}`);
for (const skillName of skillDirs) {
  const skillPath = path.join(skillRoot, skillName, "SKILL.md");
  if (!fs.existsSync(skillPath)) {
    errors.push(`missing Skill entry: skills/${skillName}/SKILL.md`);
    continue;
  }
  const skill = fs.readFileSync(skillPath, "utf8");
  const nameMatch = skill.match(/^---\nname: ([^\n]+)\n/m);
  const descriptionMatch = skill.match(/^description: ([^\n]+)\n/m);
  if (!nameMatch || nameMatch[1].trim() !== skillName) {
    errors.push(`Skill name does not match directory: ${skillName}`);
  }
  if (!descriptionMatch || !descriptionMatch[1].trim()) {
    errors.push(`Skill description is missing: ${skillName}`);
  }
}

const exactFiles = new Set(required);
function allowed(relativePath) {
  return exactFiles.has(relativePath)
    || /^skills\/[^/]+\/SKILL\.md$/.test(relativePath)
    || /^templates\/\.sakura\/[^/]+\.md$/.test(relativePath);
}

function walk(directory, result = []) {
  for (const entry of fs.readdirSync(directory, { withFileTypes: true })) {
    if (entry.name === ".git") continue;
    const absolutePath = path.join(directory, entry.name);
    if (entry.isDirectory()) walk(absolutePath, result);
    else result.push(path.relative(root, absolutePath).split(path.sep).join("/"));
  }
  return result;
}

const files = walk(root).sort();
for (const relativePath of files) {
  if (!allowed(relativePath)) errors.push(`file is outside the public allowlist: ${relativePath}`);
}

const suspiciousPatterns = [
  ["GitHub token", new RegExp("ghp_" + "[A-Za-z0-9]{20,}")],
  ["GitHub fine-grained token", new RegExp("github_" + "pat_[A-Za-z0-9_]{20,}")],
  ["private key", new RegExp("-----BEGIN " + "[A-Z ]*PRIVATE KEY-----")],
  ["AWS access key", new RegExp("AKIA" + "[0-9A-Z]{16}")],
  ["API key", new RegExp("sk-" + "[A-Za-z0-9]{20,}")],
  ["local absolute path", new RegExp("/" + "(?:Users|home)/[^\\s)`]+")],
  ["email address", /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/],
];
for (const relativePath of files) {
  const content = fs.readFileSync(path.join(root, relativePath), "utf8");
  for (const [label, pattern] of suspiciousPatterns) {
    if (pattern.test(content)) errors.push(`${label} marker found in ${relativePath}`);
  }
}

if (errors.length) {
  for (const error of errors) console.error(`ERROR: ${error}`);
  process.exit(1);
}

console.log(`public release verified: ${displayVersion}; skills=${skillDirs.length}; files=${files.length}`);
NODE
