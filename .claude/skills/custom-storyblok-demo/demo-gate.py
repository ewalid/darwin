#!/usr/bin/env python3
"""Hand-over gate for a custom Storyblok demo.

Checks the real space (Management API) and the published content (CDN)
against the always-built list in checklist.md. Prints one line per check:
PASS, FAIL (blocks hand-over) or CHECK (must be looked at by hand, e.g. in
the Visual Editor). Exits 1 if anything FAILs.

    python3 demo-gate.py --space 123 --site https://x-storyblok-demo.vercel.app/ \
        --prefix ml- [--commerce] [--layout-redesign] [--home home] \
        [--template-folder campaigns] [--library-slug block-library]

Token: STORYBLOK_MANAGEMENT_TOKEN from the environment, else from the
operator's local storyblok.env in the Darwin repo root. Never printed.
The preview token for CDN checks is read from the space's API keys.
"""
import argparse
import hashlib
import json
import os
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request

ap = argparse.ArgumentParser()
ap.add_argument("--space", required=True, type=int)
ap.add_argument("--site", required=True, help="deployed site URL (Vercel)")
ap.add_argument("--prefix", required=True, help="name prefix of the blocks built for this demo, e.g. ml-")
ap.add_argument("--home", default="home", help="home story full_slug")
ap.add_argument("--template-folder", default=None, help="slug of the guided-contribution folder")
ap.add_argument("--library-slug", default=None, help="full_slug of the block library page (else searched)")
ap.add_argument("--commerce", action="store_true", help="commerce prospect: merchandising grid expected")
ap.add_argument("--layout-redesign", action="store_true", help="layout redesign module chosen: home-redesign expected")
ap.add_argument("--skip-layout", default="", help="comma-separated whole-page blocks exempt from the Layout check (say why in the hand-over)")
ap.add_argument("--markets", default="", help="comma-separated market folders (Dimensions), if any")
args = ap.parse_args()

SITE = args.site.rstrip("/") + "/"
MAPI = f"https://mapi.storyblok.com/v1/spaces/{args.space}"
CDN = "https://api.storyblok.com/v2/cdn"


def token():
    t = os.environ.get("STORYBLOK_MANAGEMENT_TOKEN")
    if t:
        return t
    env = pathlib.Path(__file__).resolve().parents[3] / "storyblok.env"
    if env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("STORYBLOK_MANAGEMENT_TOKEN="):
                return line.split("=", 1)[1].strip().strip('"')
    raise SystemExit("No STORYBLOK_MANAGEMENT_TOKEN (env or storyblok.env)")


TOK = token()


def get(url, auth=True):
    for attempt in range(6):
        r = urllib.request.Request(url)
        if auth:
            r.add_header("Authorization", TOK)
        try:
            with urllib.request.urlopen(r, timeout=30) as resp:
                return resp.status, json.loads(resp.read() or b"{}")
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(1 + attempt)
                continue
            return e.code, {}
    return 429, {}


def mapi(path):
    return get(MAPI + path)[1]


def mapi_all(path, key):
    # /components and /presets ignore `page` and return everything on every page: past 100 items a
    # "fewer than 100" stop never comes, so stop when a page brings nothing new (2026-12-21).
    out, seen, page = [], set(), 1
    while True:
        sep = "&" if "?" in path else "?"
        raw = mapi(f"{path}{sep}per_page=100&page={page}").get(key, [])
        batch = [x for x in raw if x.get("id") not in seen]
        seen.update(x.get("id") for x in batch)
        out += batch
        if len(raw) < 100 or not batch:
            return out
        page += 1


results = []


def report(status, name, detail=""):
    results.append(status)
    print(f"{status:5}  {name}" + (f": {detail}" if detail else ""))


# ---- space settings ---------------------------------------------------------
space = mapi("/").get("space", {})
envs = [e.get("location", "").rstrip("/") + "/" for e in space.get("environments") or []]
ok = (space.get("domain", "").rstrip("/") + "/") == SITE and envs[:1] == [SITE]
report("PASS" if ok else "FAIL", "Preview: domain and first environment are the site",
       f"domain={space.get('domain')} first env={envs[:1]}")
langs = [l["code"] for l in space.get("options", {}).get("languages", [])]
report("CHECK", "Languages in the space are the agreed set", ", ".join(langs) or "default only")

keys = mapi("/api_keys/")
preview = next((k.get("access_token") or k.get("token") for k in (keys if isinstance(keys, list) else keys.get("api_keys", []))
                if k.get("access") == "private"), None)

# ---- blocks: presets, pictures, layouts ------------------------------------
comps = mapi_all("/components", "components")
presets = mapi_all("/presets", "presets")
mine = [c for c in comps if c["name"].startswith(args.prefix)]
defaults = [c["name"] for c in comps if c.get("preset_id")]
report("FAIL" if defaults else "PASS", "No block has a default preset", ", ".join(defaults))

by_comp = {}
for p in presets:
    by_comp.setdefault(p["component_id"], []).append(p)
no_img = [c["name"] for c in mine if not c.get("image") and not c.get("is_root")]
no_preset = [c["name"] for c in mine if not by_comp.get(c["id"]) and not c.get("is_root")]
preset_no_img = [p["name"] for c in mine for p in by_comp.get(c["id"], []) if not p.get("image")]
report("FAIL" if no_img else "PASS", f"Every {args.prefix}* block has a picker picture", ", ".join(no_img))
report("FAIL" if no_preset else "PASS", f"Every nestable {args.prefix}* block has presets", ", ".join(no_preset))
report("FAIL" if preset_no_img else "PASS", "Every preset has its own picture", ", ".join(preset_no_img))

seen, dup = {}, []
for c in mine:
    img = c.get("image")
    if img:
        h = hashlib.md5(img.split("?")[0].encode()).hexdigest()
        if h in seen:
            dup.append(f"{seen[h]} = {c['name']}")
        seen[h] = c["name"]
report("FAIL" if dup else "PASS", "No two blocks share a picture", "; ".join(dup))

skip = {x for x in args.skip_layout.split(",") if x}
# Section = any page-level block of this demo. Items (blocks that only live
# inside another block) are recognised by their group name containing "item".
# The old test looked for background/spacing fields and found 0 sections on a
# build without them, so the check passed with nothing checked (2026-12-16).
_st, _g = get(f"{MAPI}/component_groups")
item_groups = {g["uuid"] for g in ((_g or {}).get("component_groups") or []) if "item" in g["name"].lower()}
sections = [c for c in mine if not c.get("is_root") and c["name"] not in skip
            and c.get("component_group_uuid") not in item_groups]
no_layout = [c["name"] for c in sections if not any(
    k == "layout" and v.get("type") == "option" and len(v.get("options") or []) >= 2
    for k, v in (c.get("schema") or {}).items())]
report("FAIL" if no_layout else "PASS", f"Every section block ({len(sections)}) has a Layout with 2+ values",
       ", ".join(no_layout) + (f" (exempt: {', '.join(sorted(skip))})" if skip else ""))
if args.layout_redesign:
    no_rd = [c["name"] for c in sections if not any(
        o.get("value") == "redesign" for o in (c.get("schema", {}).get("layout", {}).get("options") or []))]
    report("FAIL" if no_rd else "PASS", "Layout redesign: every section block has a 'redesign' layout",
           ", ".join(no_rd))

# ---- stories ----------------------------------------------------------------
stories = mapi_all("/stories", "stories")
for s_ in stories:
    s_["full_slug"] = s_["full_slug"].rstrip("/")
# A folder and its start page can share a full_slug; the folder wins (it holds the content-type lock).
slugs = {s["full_slug"]: s for s in stories if not s.get("is_folder")}
slugs.update({s["full_slug"].rstrip("/"): s for s in stories if s.get("is_folder")})
home = slugs.get(args.home)
report("PASS" if home else "FAIL", "Home story exists", args.home)

# The page body offers only the demo's own sections (2026-12-16: the body
# allowed every starter block, 58 in the picker, though the rule existed).
if home:
    root = next((c for c in comps if c["name"] == home.get("content_type")), None)
    open_fields = [k for k, f in (root or {}).get("schema", {}).items()
                   if f.get("type") == "bloks" and not f.get("restrict_components")]
    report("FAIL" if open_fields else "PASS",
           f"Home page type {home.get('content_type')} restricts its block fields to the demo's sections",
           ", ".join(open_fields))

def has_app_tabs(name):
    c = next((x for x in comps if x["name"] == name), None)
    vals = (c or {}).get("schema", {}).values()
    seo = any(v.get("field_type") == "sb-ai-seo" for v in vals)
    ana = any(v.get("type") == "custom" and "analytic" in (v.get("field_type") or "") for v in vals)
    return seo, ana

page_types = {home["content_type"]} if home else set()
folders = [s for s in stories if s.get("is_folder")]
tfolder = slugs.get(args.template_folder) if args.template_folder else None
if args.template_folder:
    full = get(f"{MAPI}/stories/{tfolder['id']}")[1].get("story", {}) if tfolder else {}
    ctypes = (full.get("content") or {}).get("content_types") or []
    report("PASS" if tfolder and ctypes else "FAIL", "Template folder is locked to a content type",
           f"{args.template_folder}: {ctypes or 'not restricted'}")
    page_types.update(ctypes)
    examples = [s for s in stories if s["full_slug"].startswith(args.template_folder + "/") and not s.get("is_folder")
                and s.get("published")]
    report("PASS" if examples else "FAIL", "Template folder has a published example story", str(len(examples)))
else:
    report("FAIL", "Template folder given", "pass --template-folder <slug>")
for t in sorted(page_types):
    seo, ana = has_app_tabs(t)
    report("PASS" if seo else "FAIL", f"AI SEO field on page type {t}")
    report("PASS" if ana else "FAIL", f"Analytics field on page type {t}")

# Library slugs are often in the prospect's language (bibliotheek, bibliothek...).
LIBRARY_WORDS = ("library", "component", "kit", "bibliot", "blokken", "bausteine", "composant", "componente")
# Match on the page's own slug segment and rank by word order, so "block-library" wins over a product
# page that merely contains "kit" (kit-scrapbooking…; 2026-12-21, PhotoSì gate picked a product page).


def lib_rank(s):
    seg = s["full_slug"].rstrip("/").split("/")[-1]
    hits = [i for i, w in enumerate(LIBRARY_WORDS) if w in seg]
    return (min(hits), s["full_slug"].count("/")) if hits else None


lib_candidates = sorted((lib_rank(s), s["full_slug"]) for s in stories if not s.get("is_folder") and lib_rank(s))
lib = slugs.get(args.library_slug) if args.library_slug else (slugs.get(lib_candidates[0][1]) if lib_candidates else None)
report("PASS" if lib and lib.get("published") else "FAIL", "Block library page exists and is published",
       lib["full_slug"] if lib else "not found")
if lib and preview:
    st, body = get(f"{CDN}/stories/{lib['full_slug']}?version=published&token={preview}", auth=False)
    used = set(json.dumps(body).split('"component": "')[1:]) if st == 200 else set()
    names = {u.split('"')[0] for u in used}
    missing = [c["name"] for c in sections if c["name"] not in names]
    report("FAIL" if missing else "PASS", "Block library shows every section block", ", ".join(missing))

if args.layout_redesign:
    rd = next((s for s in stories if s["full_slug"].endswith("home-redesign")), None)
    report("PASS" if rd and rd.get("published") else "FAIL", "home-redesign story published",
           rd["full_slug"] if rd else "not found")

root = [s["full_slug"] for s in stories if "/" not in s["full_slug"] and not s.get("is_folder")]
report("CHECK", "Top level holds only the demo (starter parked in _starter-template)",
       f"{len(root)} root stories: {', '.join(root[:12])}")

# ---- experiment, ideation room ---------------------------------------------
exps = mapi("/experiments").get("experiments", [])
running = [e for e in exps if e.get("status") in ("running", "active", "started")
           and home and home["id"] in (e.get("story_ids") or [])]
report("PASS" if running else "FAIL", "A running experiment on the home",
       ", ".join(f"{e['name']} ({e['status']})" for e in exps) or "none")
for e in running:
    full = mapi(f"/experiments/{e['id']}").get("experiment", {})
    arms = len(full.get("experiment_variants") or [])
    report("PASS" if arms >= 3 else "FAIL", f"Experiment {e['name']} has control + 2 arms (one a whole new layout)",
           f"{arms} variants")
report("CHECK", "Experiment Results tab shows the sample-data panels (Visual Editor)")

ideas = [i for i in mapi("/ideas").get("ideas", []) if not i.get("deleted_at")]
good = [i for i in ideas if i.get("content") and (i.get("unsolved_discussions_count") or 0) >= 2
        and not i.get("is_private") and i.get("story_ids")]
report("PASS" if good else "FAIL", "Ideation Room doc: shared, linked to stories, 2+ comments",
       ", ".join(i["name"] for i in good) or f"{len(ideas)} docs, none complete")

# ---- assets -----------------------------------------------------------------
afolders = mapi("/asset_folders").get("asset_folders", [])
parents = {f["parent_id"] for f in afolders if f.get("parent_id")}
assets = mapi_all("/assets", "assets")
at_root = [a for a in assets if not a.get("asset_folder_id") and not a.get("deleted_at")]
loose = [a for a in assets if a.get("asset_folder_id") in parents and not a.get("deleted_at")]
report("FAIL" if at_root else "PASS", "No asset at the library root", f"{len(at_root)} at root")
report("FAIL" if loose else "PASS", "No asset loose in a parent folder", f"{len(loose)} loose")
has_preview_folder = any("preset" in f["name"].lower() for f in afolders)
report("PASS" if has_preview_folder else "FAIL", "A 'Preset previews' asset folder exists")

# ---- languages (content API, published) ------------------------------------
if preview and home and langs:
    for l in langs:
        st, _ = get(f"{CDN}/stories/{args.home}?language={l}&version=published&token={preview}", auth=False)
        report("PASS" if st == 200 else "FAIL", f"Published {args.home} in {l} answers 200 on the content API", str(st))
    for m in [x for x in args.markets.split(",") if x]:
        for l in langs:
            # Market home = <market>/<home's last segment>: "de/home" both when the
            # home is "home" (Dimensions) and when it is "nl/home" (one folder per
            # storefront). Joining the full home slug gave "de/nl/home" (2026-12-16).
            mh = f"{m}/{args.home.split('/')[-1]}"
            st, _ = get(f"{CDN}/stories/{mh}?language={l}&version=published&token={preview}", auth=False)
            report("PASS" if st == 200 else "FAIL", f"Published {mh} in {l} answers 200", str(st))
    report("CHECK", "Click the language switcher in every language on one market page of the deployed site")

# ---- markets: versions and nav links (2026-12-16: dead nav links, a market
# nav pointing at its home instead of What's New, master pages missing in a
# market; each was found by the operator or late, never by the gate) -------
mk = [x for x in args.markets.split(",") if x]
master = args.home.split("/")[0] if "/" in args.home else ""
all_pages = [s for s in stories if not s.get("is_folder")]
by_uuid = {s.get("uuid"): s for s in all_pages}
if mk and master:
    groups = {}
    for s in all_pages:
        groups.setdefault(s.get("group_id"), []).append(s)
    missing = []
    for s in all_pages:
        if s["full_slug"].startswith(master + "/") and s.get("content_type") != "site-config":
            have = {x["full_slug"].split("/")[0] for x in groups.get(s.get("group_id"), []) if x.get("published")}
            missing += [f"{s['full_slug']} -> {m}" for m in mk if m not in have]
    report("FAIL" if missing else "PASS", "Every master page has a published version in each market",
           ", ".join(missing[:15]))

    def nav_links(folder):
        sc = slugs.get(f"{folder}/site-config")
        if not sc:
            return None
        out = []
        def walk(n):
            if isinstance(n, list):
                for x in n:
                    walk(x)
            elif isinstance(n, dict):
                if n.get("linktype") == "story" and n.get("id"):
                    out.append(n)
                for v in n.values():
                    walk(v)
        walk(mapi(f"/stories/{sc['id']}").get("story", {}).get("content", {}))
        return out

    master_nav = nav_links(master) or []
    bad = []
    for m in [master] + mk:
        links = nav_links(m)
        if links is None:
            continue
        for i, link in enumerate(links):
            t = by_uuid.get(link.get("id"))
            if not t or not t.get("published"):
                bad.append(f"{m}: {link.get('cached_url') or link.get('id')} missing or draft")
            elif not t["full_slug"].startswith(m + "/"):
                bad.append(f"{m}: -> {t['full_slug']} (other storefront)")
            elif m != master and i < len(master_nav):
                mt = by_uuid.get(master_nav[i].get("id"))
                if mt and mt.get("group_id") != t.get("group_id"):
                    bad.append(f"{m}: link {i + 1} -> {t['full_slug']}, master -> {mt['full_slug']}")
    report("FAIL" if bad else "PASS", "Storefront links point to published pages in the same storefront, matching the master",
           "; ".join(bad[:10]))

# ---- clean for prospect access ---------------------------------------------
folders = [s for s in stories if s.get("is_folder")]
empty = [f["full_slug"] for f in folders if not any(s.get("parent_id") == f["id"] for s in stories)]
report("FAIL" if empty else "PASS", "No empty folders", ", ".join(empty))
drafts = [s["full_slug"] for s in all_pages
          if not s.get("published") and not s["full_slug"].startswith(("_starter-template", "migration/"))]
report("CHECK" if drafts else "PASS", "No unpublished page outside _starter-template/ and migration/ (or say why)",
       ", ".join(drafts[:15]))

# ---- commerce ---------------------------------------------------------------
if args.commerce:
    grid = [c["name"] for c in comps if any(k in json.dumps(c.get("schema") or {}) for k in ('"pins"', '"pinned', '"tiles"'))]
    report("PASS" if grid else "FAIL", "Merchandising grid fields (pins / tiles) exist", ", ".join(grid))
    report("CHECK", "A pin and a tile visibly move products in the listing preview")

# ---- always by hand ---------------------------------------------------------
for item in (
    "Releases app installed and a release previews in the editor",
    "A11Y check run once on the home",
    "Visual Editor: blank add of a block renders; presets show their picture on hover",
    "Responsive gate at 375 / 768 / 1024 on every page type, scrollWidth = width",
    "Independent reviewer compared each page type (resemblance or chosen design)",
):
    report("CHECK", item)

fails = results.count("FAIL")
print(f"\n{results.count('PASS')} pass, {fails} fail, {results.count('CHECK')} to check by hand")
raise SystemExit(1 if fails else 0)
