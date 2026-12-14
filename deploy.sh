#!/usr/bin/env bash
# ============================================================================
# واژه‌گو | VazheGo — one-command publish to GitHub (repo + push + Pages + Release)
#
# استفاده:
#   GH_TOKEN=<personal access token> ./deploy.sh
#
# توکن باید این اختیارات را داشته باشد: repo, admin:org (برای ساخت مخزن در سازمان)
# یا حداقل repo روی مخزن موجود. اگر مخزن vazhego.github.io از قبل وجود داشته
# باشد، فقط پوش/تگ/رلیز انجام می‌شود.
#
# پیش‌نیازها: git, curl, jq (اختیاری برای فرمت JSON). در صورت نبود jq از python3 استفاده می‌شود.
# ============================================================================
set -euo pipefail

ORG="${ORG:-VazheGo}"
REPO="${REPO:-vazhego.github.io}"          # repo name = <org>.github.io → Pages URL: https://vazhego.github.io
BRANCH="${BRANCH:-main}"
VERSION="${VERSION:-1.1.0}"
API="https://api.github.com"
GIT_REMOTE_URL="https://x-access-token:${GH_TOKEN}@github.com/${ORG}/${REPO}.git"
PAGES_URL="https://${ORG}.github.io"       # org.github.io → vazhego.github.io

[ -z "${GH_TOKEN:-}" ] && { echo "❌ GH_TOKEN is not set. Usage: GH_TOKEN=<token> ./deploy.sh"; exit 1; }
command -v git >/dev/null || { echo "❌ git not found"; exit 1; }
command -v curl >/dev/null || { echo "❌ curl not found"; exit 1; }

json_get() { python3 -c "import json,sys;d=json.load(sys.stdin);print(d$1)" 2>/dev/null || true; }

api() { curl -sS -H "Authorization: Bearer ${GH_TOKEN}" -H "Accept: application/vnd.github+json" "$@"; }

echo "==> 1/6 Checking token & organization ${ORG}..."
login=$(api "${API}/user" | json_get "['login']")
[ -z "${login}" ] && { echo "❌ Token invalid or API unreachable."; exit 1; }
echo "    authenticated as: ${login}"

echo "==> 2/6 Creating repository ${ORG}/${REPO} (skipped if exists)..."
api -X POST "${API}/orgs/${ORG}/repos" \
  -d "{\"name\":\"${REPO}\",\"description\":\"واژه‌گو | VazheGo — Free open-source Persian teleprompter (fa/en, RTL, dark mode, offline). https://${ORG}.github.io\",\"homepage\":\"https://${ORG}.github.io\",\"public\":true,\"has_issues\":true,\"has_wiki\":false,\"auto_init\":false}" \
  | json_get "['full_name']" >/dev/null 2>&1 || true

exists=$(api "${API}/repos/${ORG}/${REPO}" | json_get "['full_name']")
[ "${exists}" != "${ORG}/${REPO}" ] && { echo "❌ Could not create/find ${ORG}/${REPO}. Check token scopes (repo, admin:org)."; exit 1; }
echo "    repository ready: ${exists}"

# repo metadata (topics + description) — best effort
echo "==> 3/6 Setting repo topics & description..."
api -X PUT "${API}/repos/${ORG}/${REPO}" \
  -d "{\"description\":\"واژه‌گو | VazheGo — Free open-source Persian teleprompter (fa/en, RTL, dark mode, offline)\",\"homepage\":\"https://${ORG}.github.io\"}" >/dev/null || true
api -X PUT "${API}/repos/${ORG}/${REPO}/topics" \
  -H "Accept: application/vnd.github.mercy-preview+json" \
  -d '{"names":["teleprompter","persian","farsi","rtl","bilingual","pwa","open-source","github-pages","seo","dark-mode","vazhego"]}' >/dev/null || true

echo "==> 4/6 Preparing git & pushing..."
cd "$(dirname "$0")"
if [ ! -d .git ]; then
  git init -b "${BRANCH}"
  git config user.name  "${GIT_NAME:-$(api "${API}/user" | json_get "['name']" || echo "${login}")}"
  git config user.email "${GIT_EMAIL:-${login}@users.noreply.github.com}"
fi
git remote remove origin 2>/dev/null || true
git remote add origin "${GIT_REMOTE_URL}"
git add -A
if git diff --cached --quiet; then
  echo "    nothing to commit — pushing existing history"
else
  git commit -m "feat: VazheGo v${VERSION} — bilingual Persian teleprompter site

- Persian (fa-IR, RTL) + English (en, LTR) static site
- rAF scroll-engine teleprompter with 10 speed levels, mirroring, countdown
- dark/light theme with OS detection and persistence
- SEO/GEO: canonical, hreflang, OG/Twitter, JSON-LD, sitemap, robots, llms.txt
- Vazirmatn font (OFL) embedded; MIT code license"
fi
git push -u origin "${BRANCH}" --force-with-lease || git push -u origin "${BRANCH}"
echo "    pushed to ${BRANCH}"

echo "==> 5/6 Creating gh-pages branch & enabling GitHub Pages..."
# publishable branch: only _site content
TMP_W=$(mktemp -d)
cp -r _site/. "${TMP_W}/"
(cd "${TMP_W}" && git init -q -b gh-pages \
  && git config user.name "VazheGo CI" && git config user.email "ci@vazhego.github.io" \
  && git add -A && git commit -qm "deploy: VazheGo site v${VERSION} (built from main)" \
  && git push -qf "${GIT_REMOTE_URL}" gh-pages)
rm -rf "${TMP_W}"
api -X POST "${API}/repos/${ORG}/${REPO}/pages" \
  -d "{\"source\":{\"branch\":\"gh-pages\",\"path\":\"/\"}}" >/dev/null 2>&1 || true
pages_info=$(api "${API}/repos/${ORG}/${REPO}/pages")
status=$(echo "${pages_info}" | json_get "['status']")
echo "    Pages status: ${status:-building} (branch: gh-pages)"

echo "==> 6/6 Creating release v${VERSION}..."
git tag -a "v${VERSION}" -m "VazheGo v${VERSION} — first public release"
git push origin "v${VERSION}" 2>/dev/null || true
notes=$(python3 - << 'PYNOTES'
import re
try:
    txt = open('CHANGELOG.md', encoding='utf-8').read()
    # section for this version up to the next version heading (or EOF)
    m = re.search(r'## \[?' + VERSION.replace('.', '\\.') + r'\]?[^\n]*\n(.*?)(?=\n## \[|\Z)', txt, re.S)
    print(m.group(1).strip() if m else '')
except Exception:
    pass
PYNOTES
)
[ -z "${notes}" ] && notes="VazheGo v${VERSION} — bilingual Persian teleprompter, dark mode, SEO/GEO, offline-capable. See CHANGELOG.md."
body=$(python3 -c "import json,sys; print(json.dumps(sys.argv[1]))" "${notes}")
rel_url=$(api -X POST "${API}/repos/${ORG}/${REPO}/releases" \
  -d "{\"tag_name\":\"v${VERSION}\",\"target_commitish\":\"${BRANCH}\",\"name\":\"واژه‌گو VazheGo v${VERSION}\",\"body\":${body},\"draft\":false,\"prerelease\":false}" \
  | json_get "['html_url']")
if [ -n "${rel_url}" ]; then
  echo "    release: ${rel_url}"
else
  echo "    release may already exist (check the Releases tab)"
fi

cat <<DONE

✅ تمام شد!

🌐 سایت:       https://${ORG}.github.io  (چند دقیقه اول Build طول می‌کشد)
📦 مخزن:        https://github.com/${ORG}/${REPO}
🏷️ Release:     v${VERSION}

نکته: دامنهٔ vazhego.ir را بعداً از Settings → Pages → Custom domain وصل کنید.
DONE
