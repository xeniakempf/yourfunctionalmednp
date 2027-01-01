"""Build the site from src/ into two outputs:
  site/     deployable folder for Netlify (shared CSS/JS/images as files, pretty URLs)
  preview/  one self-contained HTML fragment per page for Claude artifact previews
Run: python3 src/build.py
"""
import base64, html, json, os, re, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog"))
from render import build_posts
import schema
from blog_posts import POSTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
ASSETS = os.path.join(SRC, "assets")
SITE = os.path.join(ROOT, "site")
PREVIEW = os.path.join(ROOT, "preview")

PAGES = [
    {"slug": "index", "path": "/", "out": "index.html", "name": "Your Functional Health",
     "title": "Functional Medicine & Integrative Psychiatry in Austin, TX | Your Functional Health",
     "desc": "Functional medicine, integrative psychiatry, BHRT and integrative primary care with Xenia Kempf, FNP-C. In person in Austin, TX, and by secure video anywhere in Texas."},
    {"slug": "functional-medicine-austin", "path": "/functional-medicine-austin",
     "out": "functional-medicine-austin.html", "name": "Functional Medicine Page",
     "title": "Functional Medicine in Austin, TX | Your Functional Health",
     "desc": "Root-cause functional medicine for gut, hormone, metabolic and energy problems. Advanced lab testing and a written plan. In person in Austin or by video across Texas."},
    {"slug": "virtual-care-texas", "path": "/virtual-care-texas",
     "out": "virtual-care-texas.html", "name": "Virtual Care Across Texas",
     "title": "Virtual Primary Care & Functional Medicine Across Texas | Your Functional Health",
     "desc": "Virtual primary care, functional medicine, BHRT and mold detox anywhere in Texas, including Midland, Odessa, Beaumont, Lubbock, Amarillo, Tyler, Houston, Dallas and San Antonio."},
    {"slug": "integrative-primary-care", "path": "/integrative-primary-care",
     "out": "integrative-primary-care.html", "name": "Integrative Primary Care Page",
     "title": "Integrative Direct Primary Care in Texas | Your Functional Health",
     "desc": "Integrative direct primary care membership for adults across Texas. Same- or next-day virtual visits, unlimited messaging, urgent care, and labs twice a year, from $159/month."},
    {"slug": "online-urgent-care-texas", "path": "/online-urgent-care-texas",
     "out": "online-urgent-care-texas.html", "name": "Urgent Care & Refills Page",
     "title": "Online Urgent Care & Prescription Refills in Texas | Your Functional Health",
     "desc": "Pay-per-visit online urgent care and prescription refills for adults anywhere in Texas. $59 sick visits, $39 refills. No membership or insurance needed."},
    {"slug": "uti-treatment-online-texas", "path": "/uti-treatment-online-texas", "out": "uti-treatment-online-texas.html", "name": "UTI Treatment Page",
     "title": "Online UTI Treatment in Texas | $59 Visit", "desc": "UTI treatment by video or phone for adults anywhere in Texas. $59 visit, no insurance needed. Start treatment right away, with urine testing at Quest."},
    {"slug": "sinus-infection-treatment-online-texas", "path": "/sinus-infection-treatment-online-texas", "out": "sinus-infection-treatment-online-texas.html", "name": "Sinus Infection Page",
     "title": "Sinus Infection Treatment Online in Texas | $59 Visit", "desc": "Sinus infection? See a Texas nurse practitioner by video or phone for $59, no insurance needed. Antibiotics when you need them, a clear plan when you don't."},
    {"slug": "book", "path": "/book-appointment-practice-better", "out": "book-appointment-practice-better.html", "name": "Booking Page",  # unlisted: never link it from the site
     "title": "Book an Appointment | Your Functional Health", "noindex": True,
     "desc": "Book online with Xenia Kempf, FNP-C: free discovery calls, new patient visits, follow-ups, urgent care, refills, memberships and labs."},
    {"slug": "functional-integrative-psychiatry-texas", "path": "/functional-integrative-psychiatry-texas",
     "out": "functional-integrative-psychiatry-texas.html", "name": "Integrative Psychiatry Page",
     "title": "Integrative Psychiatry in Austin, TX | Your Functional Health",
     "desc": "Metabolic and integrative psychiatry for anxiety, depression and ADHD in Austin and by video across Texas. Lab-guided, root-cause care with medication only when needed."},    {"slug": "menopause-clinic-texas", "path": "/menopause-clinic-texas",
     "out": "menopause-clinic-texas.html", "name": "BHRT & Hormones Page",
     "title": "Menopause Clinic & BHRT in Austin, TX | Your Functional Health",
     "desc": "Bioidentical hormone therapy for perimenopause and menopause, plus natural hormone balancing. Labs first, FDA-approved hormones. In person in Austin or by video across Texas."},    {"slug": "glp1-weight-loss-texas", "path": "/glp1-weight-loss-texas",
     "out": "glp1-weight-loss-texas.html", "name": "GLP-1 Weight Loss Page",
     "title": "GLP-1 Weight Loss in Texas | Semaglutide & Tirzepatide | Your Functional Health",
     "desc": "Virtual GLP-1 weight loss across Texas with semaglutide or tirzepatide from $30/week, paired with nutrition, strength and metabolic care. $45 consult."},    {"slug": "peptide-therapy-austin", "path": "/peptide-therapy-austin",
     "out": "peptide-therapy-austin.html", "name": "Peptide Therapy Page",
     "title": "Peptide Therapy in Austin, TX | Your Functional Health",
     "desc": "Clinician-supervised peptide therapy in Austin and across Texas for recovery, metabolism, sleep, gut health and healthy aging. Labs first, pharmaceutical grade, delivered to your door."},    {"slug": "mold-detox-in-texas", "path": "/mold-detox-in-texas",
     "out": "mold-detox-in-texas.html", "name": "Mold Detox Page",
     "title": "Mold Detox & Mold Illness Treatment in Texas | Your Functional Health",
     "desc": "Mold detox with a mold-literate provider: mycotoxin testing, a four-phase protocol and video visits anywhere in Texas. Clear brain fog, reduce sensitivities and restore energy."},
    {"slug": "functional-medicine-lab-testing", "path": "/functional-medicine-lab-testing",
     "out": "functional-medicine-lab-testing.html", "name": "Lab Testing Page",
     "title": "Functional Medicine Lab Testing | At-Home Kits | Your Functional Health",
     "desc": "At-home functional medicine lab tests: gut, mycotoxins, environmental toxins, organic acids, hormones, food sensitivity, methylation, DNA and immunology. Order with or without a results review."},
    {"slug": "lab-analysis", "path": "/lab-analysis", "out": "lab-analysis.html", "name": "Lab Analysis Page",
     "title": "Online Lab Results Analysis | Your Functional Health",
     "desc": "Bring your own labs. Written analysis of blood work or functional medicine tests by a Texas nurse practitioner, in a private dashboard. From $59."},
    {"slug": "resources", "path": "/resources",
     "out": "resources.html", "name": "Resources Page",
     "title": "Free Functional Medicine Guides & Resources | Your Functional Health",
     "desc": "Free printable guides on gut health, anti-inflammatory nutrition, sleep, stress and toxin-free living, safer personal care product lists, and thyroid and mold illness quizzes."},
    {"slug": "store", "path": "/store",
     "out": "store.html", "name": "Store Page",
     "title": "Store | Supplements, Mira Hormone Tracking & Wellness Picks | Your Functional Health",
     "desc": "Professional-grade supplements through Fullscript, Mira at-home hormone tracking with a discount code, and the everyday wellness products Xenia recommends."},
    {"slug": "clinicians", "path": "/clinicians", "out": "clinicians.html", "name": "Clinicians Page",
     "title": "Clinical Reference Apps for Prescribers: BHRT & Antibiotics | Your Functional Health",
     "desc": "BHRT Navigator and Antibiotic Guide by Xenia Kempf, FNP-C: point-of-care reference apps for NP, PA and physician prescribers, plus a 184-page BHRT course."},
    {"slug": "bhrt-navigator", "path": "/bhrt-navigator", "out": "bhrt-navigator.html", "name": "BHRT Navigator",
     "title": "BHRT Navigator: Hormone Therapy App & Course for Clinicians | Your Functional Health",
     "desc": "BHRT Navigator by Xenia Kempf, FNP-C: a point-of-care hormone therapy reference app and 184-page course for primary care, NP and PA prescribers."},
    {"slug": "antibiotic-guide", "path": "/antibiotic-guide", "out": "antibiotic-guide.html", "name": "Antibiotic Guide",
     "title": "Antibiotic Guide: Empiric Antibiotic & Pediatric Dosing App | Your Functional Health",
     "desc": "Antibiotic Guide by Xenia Kempf, FNP-C: empiric antibiotic choices for 100+ conditions, weight-based pediatric dosing and ready-to-copy prescriptions."},
    {"slug": "pp", "path": "/pp", "out": "pp.html", "name": "Privacy Policy",
     "title": "Privacy Policy | Your Functional Health",
     "desc": "How the Your Functional Health website collects, uses and protects your information."},
    {"slug": "terms-of-use", "path": "/terms-of-use", "out": "terms-of-use.html", "name": "Terms of Use",
     "title": "Terms of Use | Your Functional Health",
     "desc": "Terms of use for the Your Functional Health website, yourfunctionalmednp.com."},
    {"slug": "404", "path": "/404", "out": "404.html", "name": "Page Not Found",
     "title": "Page not found | Your Functional Health", "noindex": True,
     "desc": "This page has moved or no longer exists."},
    {"slug": "functional-medicine-blog", "path": "/functional-medicine-blog",
     "out": "functional-medicine-blog.html", "name": "Blog Page",
     "title": "Functional Medicine Blog | Hormones, Gut, Mental Health & More | Your Functional Health",
     "desc": "Articles from Xenia Kempf, FNP-C on hormones and BHRT, gut health, integrative psychiatry, mold toxicity, peptides, GLP-1s and root-cause care in Austin and across Texas."},
]

# Old Wix addresses -> where that content lives now (permanent 301s; works on any domain).
OLD_TO_NEW = [
    # short / ad landing addresses (Google Ads uses /bhrt)
    ("/bhrt", "/menopause-clinic-texas"), ("/bhrt-texas", "/menopause-clinic-texas"),
    ("/menopause", "/menopause-clinic-texas"), ("/hormones", "/menopause-clinic-texas"),
    ("/glp1-weight-loss", "/glp1-weight-loss-texas"), ("/glp1", "/glp1-weight-loss-texas"),
    ("/mold-detox", "/mold-detox-in-texas"), ("/functional-medicine", "/functional-medicine-austin"),
    ("/urgent-care", "/online-urgent-care-texas"), ("/doctors-note", "/online-urgent-care-texas#work-note"), ("/refills", "/online-urgent-care-texas#refills"),
    ("/primary-care", "/integrative-primary-care"), ("/psychiatry", "/functional-integrative-psychiatry-texas"),
    ("/peptides", "/peptide-therapy-austin"), ("/labs", "/functional-medicine-lab-testing"),
    # Wix's sitemap files (search engines have these on record)
    ("/blog-posts-sitemap.xml", "/sitemap.xml"), ("/blog-categories-sitemap.xml", "/sitemap.xml"),
    ("/pricing-plans-sitemap.xml", "/sitemap.xml"), ("/pages-sitemap.xml", "/sitemap.xml"),
    # services hub, booking and pricing pages
    ("/services-functional-medicine", "/#services"), ("/fees", "/#services"), ("/book-today", "/#services"),
    ("/pricing-plans/*", "/#services"), ("/plan-customization", "/#services"), ("/wellness-coaching", "/#services"),
    # about, faq, contact
    ("/about-functional-medicine", "/#about"), ("/about", "/#about"), ("/profile/*", "/#about"),
    ("/faq", "/#faq"), ("/contact-us", "/#contact"), ("/get-started", "/#contact"),
    # services that moved or merged
    ("/direct-primary-care-austin", "/integrative-primary-care"), ("/direct-primary-care-midland", "/integrative-primary-care"),
    ("/functional-psychiatry", "/functional-integrative-psychiatry-texas"),
    ("/hormone-balancing-in-functional-medicine", "/menopause-clinic-texas"),
    ("/bioidentical-hormone-replacement-texas", "/menopause-clinic-texas"),
    ("/weight-loss-with-peptides", "/glp1-weight-loss-texas"),
    ("/peptide-therapy", "/peptide-therapy-austin"),
    ("/mold-detoxification-in-texas", "/mold-detox-in-texas"), ("/general-4", "/mold-detox-in-texas"),
    ("/gut-health", "/functional-medicine-austin#gut"), ("/metabolic-health", "/functional-medicine-austin#metabolic"),
    ("/energy-regulation-through-functional-medicine", "/functional-medicine-austin#energy"),
    # individual lab test pages -> sections of the Functional Labs page
    ("/functional-medicine-packages", "/functional-medicine-lab-testing"),
    ("/gut-health-testing-gut-zoomer", "/functional-medicine-lab-testing#gut"),
    ("/mycotoxin-testing-mold-illness", "/functional-medicine-lab-testing#mycotoxin"),
    ("/environmental-toxin-testing", "/functional-medicine-lab-testing#toxins"),
    ("/organic-acid-testing-texas", "/functional-medicine-lab-testing#oat"),
    ("/hormone-testing-functional-medicine", "/functional-medicine-lab-testing#hormones"),
    ("/food-sensitivity-testing-at-home", "/functional-medicine-lab-testing#food"),
    ("/methylation-genomics-testing", "/functional-medicine-lab-testing#methylation"),
    ("/genetic-snp-testing", "/functional-medicine-lab-testing#snp"),
    ("/immunology-panel-texas", "/functional-medicine-lab-testing#immunology"),
    # quizzes and guides -> Resources
    ("/thyroid-health-quiz", "/resources#thyroid-quiz"), ("/mold-illness-quiz", "/resources#mold-quiz"),
    ("/wellness-tips-and-guides", "/resources#wellness"), ("/nutrition-tips-and-guides", "/resources#nutrition"),
    ("/toxin-free-resources", "/resources#products"), ("/about-1", "/resources"),
    ("/recipes", "/resources"), ("/challenges", "/resources"),
    # old blog category pages -> blog filtered to the matching topic
    *[(f"/functional-medicine-blog/categories/{c}", f"/functional-medicine-blog#topic-{t}") for c, t in [
        ("gut-health", "gut-immune"), ("immune-health", "gut-immune"), ("mcas", "gut-immune"),
        ("hormone-replacement", "hormones"), ("menopause", "hormones"), ("bhrt", "hormones"), ("hormone-health", "hormones"),
        ("mental-health", "mental-health"), ("functional-psychiatry", "mental-health"), ("integrative-psychiatry", "mental-health"),
        ("mold-toxicity", "mold-detox"),
        ("peptides", "peptides-longevity"), ("longevity", "peptides-longevity"), ("anti-aging", "peptides-longevity"),
        ("snp-testing", "peptides-longevity"), ("genetics", "peptides-longevity"),
        ("weight-loss", "weight-metabolism"), ("diabetes", "weight-metabolism"),
        ("austin-functional-medicine", "functional-medicine"), ("direct-primary-care", "functional-medicine"),
        ("skin-hair", "functional-medicine"), ("skin-health", "functional-medicine"), ("pans-pandas", "functional-medicine")]],
    # Old Wix blog tag/page/hashtag addresses. Listed explicitly because the catch-all below never fires
    # (live 404 on 2026-12-04): its pattern also matches its own target, so Netlify skips it.
    ("/functional-medicine-blog/tags/*", "/functional-medicine-blog"),
    ("/functional-medicine-blog/hashtags/*", "/functional-medicine-blog"),
    ("/functional-medicine-blog/page/*", "/functional-medicine-blog"),
    ("/functional-medicine-blog/*", "/functional-medicine-blog"), ("/blog", "/functional-medicine-blog"),
    ("/post", "/functional-medicine-blog"),
]
# Old Wix PDF addresses (/_files/ugd/01b06b_<id>.pdf) -> the same file in /downloads
_wix = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "downloads", "wix-files.json")
if os.path.exists(_wix):
    OLD_TO_NEW += [(f"/_files/ugd/01b06b_{k}.pdf", v) for k, v in sorted(json.load(open(_wix)).items())]

REDIRECTS = ("# Old Wix addresses -> new pages\n"
             + "".join(f"{a:<62} {b:<52} 301\n" for a, b in OLD_TO_NEW)
             + "\n# Test site only: anything not built yet falls through to the current site.\n"
               "# This rule only applies on the netlify.app address, never on yourfunctionalmednp.com.\n"
               "https://yourfunctionalmednp.netlify.app/*  https://www.yourfunctionalmednp.com/:splat  302\n")

IMAGES = {"{{LOGO}}": ("logo.png", "image/png"), "{{LOGO_LIGHT}}": ("logo-light.png", "image/png"),
          "{{XENIA}}": ("xenia.jpg", "image/jpeg"), "{{HG}}": ("healthgrades.png", "image/png"),
          "{{FS_LOGO}}": ("fullscript-logo.png", "image/png")}
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400'
         '&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">\n')


def read(*p):
    with open(os.path.join(SRC, *p), encoding="utf-8") as f:
        return f.read()


def fill_images(html, inline):
    for key, (fname, mime) in IMAGES.items():
        if inline:
            with open(os.path.join(ASSETS, fname), "rb") as f:
                val = f"data:{mime};base64," + base64.b64encode(f.read()).decode()
        else:
            val = "/images/" + fname
        html = html.replace(key, val)
    return html


# Search-engine ownership tags carried over from the Wix site (Google, Pinterest, Bing, Yandex). Home page only.
VERIFY = ('<meta name="google-site-verification" content="zsnpuefPDw2QS2wUzFH67LZiZw0TM5LHiUMeHxZt4IM">\n'
          '<meta name="google-site-verification" content="LUKz2flSeiWMTerEvatBwjprpFbjcmmUHVW4cN_Cyq4">\n'
          '<meta name="p:domain_verify" content="05b5f6126281e3dd69f3eab43902cb96">\n'
          '<meta name="msvalidate.01" content="4B9A14AA7A7A35629E21825BBD708E29">\n'
          '<meta name="yandex-verification" content="c5550fdd30045b26">\n')
SITE_URL = "https://www.yourfunctionalmednp.com"
# Page titles, descriptions and social share text (edit src/seo.json)
SEO = json.load(open(os.path.join(SRC, "seo.json"), encoding="utf-8"))
ICONS = ('<link rel="icon" href="/favicon.ico" sizes="any">\n'
         '<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">\n'
         '<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png">\n'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
         '<link rel="manifest" href="/site.webmanifest">\n'
         '<meta name="theme-color" content="#155863">\n')
INDEX = '<meta name="robots" content="index, follow, max-image-preview:large">\n'


def esc(v):
    return v.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def social(kind, url, title, desc, image, alt):
    """Open Graph (Facebook, LinkedIn, iMessage, WhatsApp...) and X/Twitter share tags."""
    return (f'<meta property="og:type" content="{kind}">\n<meta property="og:site_name" content="Your Functional Health">\n'
            f'<meta property="og:locale" content="en_US">\n'
            f'<meta property="og:title" content="{esc(title)}">\n<meta property="og:description" content="{esc(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{image}">\n'
            f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{esc(alt)}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{esc(title)}">\n'
            f'<meta name="twitter:description" content="{esc(desc)}">\n<meta name="twitter:image" content="{image}">\n')


def page_meta(p, body):
    """Social share tags + schema.org data for a regular page."""
    url = SITE_URL + ("/" if p["path"] == "/" else p["path"])
    sp = SEO["pages"].get(p["path"], {})
    img = SITE_URL + "/images/share/" + ("home" if p["path"] == "/" else p["slug"]) + ".jpg"
    og_title = sp.get("og_title") or p["title"]
    return (social("website", url, og_title, sp.get("og_desc") or p["desc"], img, og_title + " | Your Functional Health")
            + f'<script type="application/ld+json">{schema.page_graph(p["path"], p["title"], p["desc"], body, p["name"])}</script>\n')


def build():
    css, js = read("partials", "style.css"), read("partials", "script.js")
    header, footer = read("partials", "header.html"), read("partials", "footer.html")
    built = json.dumps([p["path"] for p in PAGES])
    for p in PAGES:
        sp = SEO["pages"].get(p["path"], {})
        p["title"], p["desc"] = sp.get("title", p["title"]), sp.get("desc", p["desc"])
        if sp.get("index") is False:
            p["noindex"] = True

    for d in (SITE, PREVIEW):
        shutil.rmtree(d, ignore_errors=True)
    os.makedirs(os.path.join(SITE, "images"))
    os.makedirs(os.path.join(SITE, "assets"))
    os.makedirs(PREVIEW)
    # Until launch: any path without a file here goes to the same path on the current (Wix) site.
    # Netlify serves real files first, so finished pages are never redirected.
    with open(os.path.join(SITE, "_redirects"), "w", encoding="utf-8") as f:
        f.write(REDIRECTS)
    for fname, _ in IMAGES.values():
        shutil.copy(os.path.join(ASSETS, fname), os.path.join(SITE, "images", fname))
    # Xenia's own photos, referenced from page configs as "/images/<name>"
    photo_dir = os.path.join(ASSETS, "photos")
    own_photos = sorted(os.listdir(photo_dir)) if os.path.isdir(photo_dir) else []
    for fname in own_photos:
        shutil.copy(os.path.join(photo_dir, fname), os.path.join(SITE, "images", fname))
    # favicons (browser tab, Google results, phone home screens)
    for fname in os.listdir(os.path.join(ASSETS, "icons")):
        if fname != "tree-master.png":
            shutil.copy(os.path.join(ASSETS, "icons", fname), os.path.join(SITE, fname))
    with open(os.path.join(SITE, "site.webmanifest"), "w", encoding="utf-8") as f:
        json.dump({"name": "Your Functional Health", "short_name": "Your Functional Health",
                   "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                             {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}],
                   "theme_color": "#155863", "background_color": "#ffffff", "display": "browser"}, f)
    # social share images (made by src/tools/make_share_images.py)
    shutil.copytree(os.path.join(ASSETS, "share"), os.path.join(SITE, "images", "share"),
                    ignore=shutil.ignore_patterns("_photos"))
    with open(os.path.join(SITE, "assets", "site.css"), "w", encoding="utf-8") as f:
        f.write(css)
    with open(os.path.join(SITE, "assets", "site.js"), "w", encoding="utf-8") as f:
        f.write(js)

    for p in PAGES:
        body = read("pages", p["slug"] + ".html")
        page_js = read("pages", p["slug"] + ".js") if os.path.exists(os.path.join(SRC, "pages", p["slug"] + ".js")) else ""
        config = f"<script>\n{page_js}</script>\n" if page_js else ""
        preview_cfg = config
        for fname in own_photos:  # previews can't load site files, so embed her photos
            ref = f'"/images/{fname}"'
            if ref in preview_cfg:
                with open(os.path.join(photo_dir, fname), "rb") as f:
                    mime = "image/png" if fname.lower().endswith(".png") else "image/jpeg"
                    preview_cfg = preview_cfg.replace(ref, '"data:' + mime + ';base64,' + base64.b64encode(f.read()).decode() + '"')
        content = f'{header}\n<main id="top">\n{body}\n</main>\n\n{footer}\n'

        # deployable page
        canonical = "https://www.yourfunctionalmednp.com" + ("" if p["path"] == "/" else p["path"])
        doc = ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
               "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
               f"<title>{esc(p['title'])}</title>\n<meta name=\"description\" content=\"{esc(p['desc'])}\">\n"
               + ("<meta name=\"robots\" content=\"noindex\">\n" if p.get("noindex") else INDEX + f"<link rel=\"canonical\" href=\"{canonical}\">\n")
               + (VERIFY if p["path"] == "/" else "")
               + ("" if p.get("noindex") else page_meta(p, body))
               + ICONS
               + f"{FONTS}<link rel=\"stylesheet\" href=\"/assets/site.css\">\n</head>\n<body>\n"
               f"{fill_images(content, False)}{config}<script src=\"/assets/site.js\"></script>\n</body>\n</html>\n")
        out = os.path.join(SITE, p["out"])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(doc)

        # self-contained preview fragment
        frag = (f"<title>{p['name']}</title>\n<meta name=\"description\" content=\"{p['desc']}\">\n{FONTS}"
                f"<style>\n{css}</style>\n\n{fill_images(content, True)}{preview_cfg}<script>\n{js}</script>\n")
        with open(os.path.join(PREVIEW, p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(frag)
        print("built", p["path"])

    # downloadable PDFs (guides, product lists) -> /downloads/...
    dl = os.path.join(ASSETS, "downloads")
    if os.path.isdir(dl):
        shutil.copytree(dl, os.path.join(SITE, "downloads"), ignore=shutil.ignore_patterns("*.json"))

    # blog posts: /post/<slug>, same URLs as on Wix
    blog_img_dir = os.path.join(ASSETS, "blog")
    if os.path.isdir(blog_img_dir):
        shutil.copytree(blog_img_dir, os.path.join(SITE, "images", "blog"), dirs_exist_ok=True)
    posts = build_posts()
    os.makedirs(os.path.join(PREVIEW, "post"), exist_ok=True)
    for p in posts:
        content = f'{header}\n<main id="top">\n{p["html"]}\n</main>\n\n{footer}\n'
        canonical = "https://www.yourfunctionalmednp.com" + p["path"]
        sp = SEO["posts"].get(p["slug"], {})
        p["title"], p["desc"] = sp.get("title", p["title"]), sp.get("desc", p["desc"])
        ld = json.loads(p["jsonld"])
        ld["description"] = p["desc"]
        p["jsonld"] = json.dumps(ld, ensure_ascii=False)
        share = f"{SITE_URL}/images/share/post/{p['slug']}.jpg"
        doc = ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
               "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
               f"<title>{esc(p['title'])}</title>\n<meta name=\"description\" content=\"{esc(p['desc'])}\">\n"
               + INDEX + f"<link rel=\"canonical\" href=\"{canonical}\">\n"
               + social("article", canonical, p["name"], p["desc"], share, p["name"])
               + f"<meta property=\"article:published_time\" content=\"{ld.get('datePublished', '')}\">\n"
               "<meta property=\"article:author\" content=\"Xenia Kempf, FNP-C\">\n"
               + ICONS
               + f"{FONTS}<link rel=\"stylesheet\" href=\"/assets/site.css\">\n"
               f"<script type=\"application/ld+json\">{schema.post_graph(p['jsonld'], p['path'], p['name'], None)}</script>\n</head>\n<body>\n"
               f"{fill_images(content, False)}<script>window.PAGE={{photos:{{}}}};</script>\n"
               "<script src=\"/assets/site.js\"></script>\n</body>\n</html>\n")
        out = os.path.join(SITE, p["out"])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(doc)
        frag = (f"<title>{p['name']}</title>\n{FONTS}<style>\n{css}</style>\n\n{fill_images(content, True)}"
                f"<script>window.PAGE={{photos:{{}}}};</script>\n<script>\n{js}</script>\n")
        with open(os.path.join(PREVIEW, "post", p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(frag)
    print("built", len(posts), "blog posts")

    # sitemap.xml + robots.txt
    dates = {q[0]: q[2][:10] for q in POSTS}
    urls = [(SITE_URL + ("/" if p["path"] == "/" else p["path"]), None) for p in PAGES if not p.get("noindex")]
    urls += [(SITE_URL + p["path"], dates.get(p["slug"])) for p in posts]
    with open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u, d in urls:
            f.write(f"  <url><loc>{u}</loc>" + (f"<lastmod>{d}</lastmod>" if d else "") + "</url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(SITE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    print("sitemap:", len(urls), "URLs")

    # llms.txt: plain-language summary for AI assistants (https://llmstxt.org)
    def _price(o):
        if "price" in o:
            return f"${o['price']}"
        ps = o["priceSpecification"]
        return f"${ps['minPrice']}–${ps['maxPrice']}/{ps['unitText']}"

    def _prices(v):
        offers = v.get("offers") or []
        if not offers:
            return ""
        return " Prices: " + "; ".join(f"{o['name']} {_price(o)}" for o in offers) + "."

    svc_lines = "".join(f"- [{v['name']}]({SITE_URL}{k}): {v['description']}{_prices(v)}\n"
                        for k, v in schema.SERVICES.items())
    lab_html = open(os.path.join(SRC, "pages", "functional-medicine-lab-testing.html"), encoding="utf-8").read()
    lab_cat = schema.lab_catalog(lab_html) or {"itemListElement": []}
    lab_lines = "".join(
        f"- {o['name']}" + (f" ({o['itemOffered']['description']})" if o["itemOffered"].get("description") else "") + ": " + (f"${o['price']}" if "price" in o else f"from ${o['priceSpecification']['minPrice']}") + "\n"
        for o in lab_cat["itemListElement"])
    post_lines = "".join(f"- [{q[1]}]({SITE_URL}/post/{q[0]})\n" for q in POSTS)
    # Peptides offered, read from the peptide page so llms.txt stays in step with it
    pep_html = open(os.path.join(SRC, "pages", "peptide-therapy-austin.html"), encoding="utf-8").read()
    pep_sec = re.search(r'<section[^>]*id="peptides".*?</section>', pep_html, re.S)
    pep_lines = ""
    if pep_sec:
        for grp, ul in re.findall(r'<h3>(.*?)</h3>\s*<ul>(.*?)</ul>', pep_sec.group(0), re.S):
            items = [html.unescape(re.sub(r"<[^>]+>", "", li)).strip() for li in re.findall(r"<li>(.*?)</li>", ul, re.S)]
            names = [i.split(":")[0].strip() for i in items]
            pep_lines += f"- {html.unescape(grp)}: " + "; ".join(names) + "\n"
    profile_lines = "".join(f"- {u}\n" for u in schema.PROFILES_XENIA + schema.PROFILES_ORG)
    with open(os.path.join(SITE, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("# Your Functional Health\n\n"
                "> Functional medicine practice in Austin, Texas, led by Xenia Kempf, MSN, APRN, FNP-C. In person in Austin "
                "and by secure video anywhere in Texas, including Austin, Round Rock, Cedar Park, Georgetown, San Antonio, "
                "Houston, Dallas, Midland, Odessa, Lubbock, Amarillo, San Angelo, Tyler and Beaumont. Cash-pay with "
                "published prices; HSA/FSA accepted; superbills for out-of-network reimbursement.\n\n"
                "Phone or text: 737-336-5959. Free 15-minute discovery call: " + SITE_URL + "/#contact\n\n"
                "## Quick facts\n\n"
                "- Insurance: the practice is cash-pay and does not bill insurance. HSA/FSA funds can be used, and a superbill "
                "is provided after each visit for out-of-network reimbursement. Insurance can still cover outside labs, imaging "
                "and prescriptions.\n"
                "- Who can be seen: patients in Texas, in person at the Austin office or by secure video anywhere in Texas. "
                "You need to be in Texas at the time of the appointment.\n"
                "- Labs: functional medicine labs are billed separately from visits and are not covered by insurance; basic "
                "bloodwork can often be run through insurance.\n\n"
                "## Services\n\n" + svc_lines +
                f"- [Virtual care across Texas]({SITE_URL}/virtual-care-texas): how video visits, local lab draws and local "
                "pharmacies work for patients anywhere in Texas, from the Permian Basin to Southeast Texas.\n"
                + (f"\n## Peptides offered\n\nChosen at a consult based on history and labs; injectable unless noted. "
                   f"Details: {SITE_URL}/peptide-therapy-austin#peptides\n\n" + pep_lines if pep_lines else "") +
                "\n## Functional lab test prices\n\n"
                f"At-home kits ordered at {SITE_URL}/functional-medicine-lab-testing; \"test + interpretation\" includes a "
                "virtual review with Xenia. HSA/FSA eligible; not covered by insurance.\n\n" + lab_lines +
                "\n## About\n\n"
                f"- [About Xenia Kempf, FNP-C]({SITE_URL}/#about)\n"
                f"- [Frequently asked questions]({SITE_URL}/#faq)\n"
                f"- [Free guides and health quizzes]({SITE_URL}/resources)\n"
                f"- [Store: practitioner-grade supplements (Fullscript), Mira hormone tracking and non-toxic picks]({SITE_URL}/store)\n"
                f"- [Blog]({SITE_URL}/functional-medicine-blog)\n"
                f"- [Clinical reference apps for clinicians: BHRT Navigator and Antibiotic Guide]({SITE_URL}/clinicians)\n"
                "\n## Profiles of Xenia Kempf and the practice elsewhere\n\n" + profile_lines +
                "\n## Clinical reference apps (for licensed prescribers)\n\n"
                f"- [BHRT Navigator]({SITE_URL}/bhrt-navigator): point-of-care hormone therapy reference app (protocols, candidacy screening, Rx cards, estradiol conversion charts, compounding calculator). $149/year; with the 184-page BHRT course, $599. App: https://bhrt.app\n"
                f"- [Antibiotic Guide]({SITE_URL}/antibiotic-guide): empiric antibiotic reference for 100+ conditions by specialty, adult and pediatric weight-based dosing with ready-to-copy prescriptions. $24.99/year. App: https://abxguide.app\n"
                f"- [Free estradiol conversion chart]({SITE_URL}/bhrt-navigator#free-chart) for prescribers\n"
                "\n## Articles\n\n" + post_lines)


if __name__ == "__main__":
    build()
