#!/usr/bin/env python3
"""
BLOOM ORAL CARE Tokyo  static site builder (renewal proposal)
Every page is generated from the shared header, footer and card markup below, so the
card interaction, fixed menu and credit stay identical on all pages.

    python3 build.py      -> writes *.html, sitemap.xml, robots.txt

Set PREVIEW = False before the site goes live on bloom-oralcare-tokyo.jp (removes noindex, adds canonical).
Website designed by Silver Fox Production ATL, Inc.
"""
import hashlib, html, json, pathlib

ROOT = pathlib.Path(__file__).parent
PREVIEW = True
SITE_URL = "https://bloom-oralcare-tokyo.jp/"
e = html.escape

def ver(p):
    return hashlib.md5((ROOT / p).read_bytes()).hexdigest()[:8]
CSS_V, JS_V = ver("assets/css/site.css"), ver("assets/js/site.js")

CLINIC = "BLOOM ORAL CARE Tokyo"
TEL, TEL_LINK = "03-6803-7570", "tel:0368037570"
BOOK = "https://reservation.stransa.co.jp/968cc995c3fbd4e0eefe6cbf6d3b059c"
INSTA = "https://www.instagram.com/bloom_oral_care_tokyo"
ZIP, ADDR = "〒108-0075", "東京都港区港南2丁目13-37 アニコムビル 1階"
STATION = "品川駅港南口から徒歩6分"
MAP_EMBED = "https://www.google.com/maps?q=%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%B8%AF%E5%8C%BA%E6%B8%AF%E5%8D%97%EF%BC%92%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%93%E2%88%92%EF%BC%93%EF%BC%97&z=16&output=embed"
MAP_LINK = "https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%B8%AF%E5%8C%BA%E6%B8%AF%E5%8D%972-13-37+%E3%82%A2%E3%83%8B%E3%82%B3%E3%83%A0%E3%83%93%E3%83%AB"
IMG = "assets/img/"

ICON = {
 "tel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "insta": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
}

NAV = [
    ("index.html#treatment", "診療案内"),
    ("doctor.html", "院長紹介"),
    ("tour.html", "院内ツアー"),
    ("price.html", "料金表"),
    ("about.html", "医院情報"),
    ("recruit.html", "採用情報"),
    ("contact.html", "お問い合わせ"),
]

ORG = {
    "@context": "https://schema.org", "@type": "Dentist", "name": CLINIC, "url": SITE_URL,
    "telephone": "+81-3-6803-7570", "image": SITE_URL + IMG + "og.jpg", "logo": SITE_URL + IMG + "logo.webp",
    "address": {"@type": "PostalAddress", "postalCode": "108-0075", "addressRegion": "東京都", "addressLocality": "港区",
                "streetAddress": "港南2丁目13-37 アニコムビル 1階", "addressCountry": "JP"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Thursday", "Friday"], "opens": "10:00", "closes": "18:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "16:00"}],
    "sameAs": [INSTA],
    "founder": {"@type": "Person", "name": "照山裕子", "jobTitle": "院長"},
}

def ext(url, label, cls="btn btn-line", icon=None):
    i = ICON.get(icon, "") if icon else ""
    return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">{i}{label}</a>'

# ------------------------------------------------------------------ shell
def head(page, title, desc, crumbs=None, extra_ld=None):
    robots = '<meta name="robots" content="noindex, nofollow">\n' if PREVIEW else ""
    url = SITE_URL + ("" if page == "index.html" else page)
    canon = "" if PREVIEW else f'<link rel="canonical" href="{url}">\n'
    lds = [ORG]
    if crumbs:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + ("" if p == "index.html" else p)} for i, (p, n) in enumerate(crumbs)]})
    if extra_ld:
        lds.append(extra_ld)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    return f'''<!DOCTYPE html>
<html lang="ja" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}{canon}<meta name="theme-color" content="#017440">
<meta property="og:type" content="{"website" if page == "index.html" else "article"}">
<meta property="og:site_name" content="{CLINIC}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}{IMG}og.jpg">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/icons/favicon.ico" sizes="any">
<link rel="icon" href="assets/icons/favicon-32.png" type="image/png">
<link rel="apple-touch-icon" href="assets/icons/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Shippori+Mincho:wght@500;600;700&display=swap">
<link rel="stylesheet" href="assets/css/site.css?v={CSS_V}">
{ld}
</head>
<body>
<a class="skip" href="#main">本文へスキップ</a>
'''

def header(page):
    links = "".join(f'<a href="{p}"{" aria-current=\"page\"" if p == page else ""}>{n}</a>' for p, n in NAV)
    return f'''<header class="site-header">
  <div class="bar">
    <a class="brand" href="index.html" aria-label="{CLINIC} トップページ"><img src="{IMG}logo.webp" alt="{CLINIC}" width="1200" height="193"></a>
    <nav class="gnav" id="gnav" aria-label="メインメニュー">{links}</nav>
    <div class="hd-cta">
      <a class="hd-tel" href="{TEL_LINK}" aria-label="電話で予約 {TEL}">{ICON["tel"]}{TEL}</a>
      <a class="btn btn-line" href="about.html#access">アクセス</a>
      <a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">{ICON["cal"]}WEB予約</a>
    </div>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="gnav" aria-label="メニューを開く"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
'''

def footer():
    nav = "".join(f'<li><a href="{p}">{n}</a></li>' for p, n in NAV)
    return f'''</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="ft-grid">
      <div class="ft-about">
        <a class="ft-logo" href="index.html"><img src="{IMG}logo.webp" alt="{CLINIC}" width="1200" height="193" loading="lazy"></a>
        <p>{ZIP} {ADDR}<br>{STATION}<br>TEL <a href="{TEL_LINK}">{TEL}</a></p>
        <p>月 火 木 金　10:00〜18:00<br>土　10:00〜16:00<br>休診日　日曜・水曜・祝日</p>
      </div>
      <div>
        <h2>Menu</h2>
        <ul>{nav}<li><a href="news.html">お知らせ</a></li><li><a href="privacy.html">個人情報保護方針</a></li></ul>
      </div>
      <div>
        <h2>Appointment</h2>
        <ul>
          <li><a href="{BOOK}" target="_blank" rel="noopener">WEB予約（外部サイト）</a></li>
          <li><a href="{TEL_LINK}">お電話 {TEL}</a></li>
          <li><a href="{MAP_LINK}" target="_blank" rel="noopener">Googleマップで見る</a></li>
          <li><a href="{INSTA}" target="_blank" rel="noopener">Instagram</a></li>
        </ul>
      </div>
    </div>
    <div class="ft-bottom">
      <small>Copyright © {CLINIC}. All Rights Reserved.</small>
      <p class="credit">Website designed by <b><a href="https://silverfoxpro.com/jap/" target="_blank" rel="noopener">Silver Fox Production ATL, Inc.</a></b></p>
    </div>
  </div>
</footer>
<nav class="mbar" aria-label="予約・アクセス">
  <a href="{TEL_LINK}">{ICON["tel"]}電話予約</a>
  <a class="main" href="{BOOK}" target="_blank" rel="noopener">{ICON["cal"]}WEB予約</a>
  <a href="about.html#access">{ICON["pin"]}アクセス</a>
</nav>
<script src="assets/js/site.js?v={JS_V}" defer></script>
</body>
</html>
'''

def page_head(en, title, img, crumbs):
    cr = " ／ ".join(f'<a href="{p}">{n}</a>' if i < len(crumbs) - 1 else f'<span aria-current="page">{n}</span>' for i, (p, n) in enumerate(crumbs))
    return f'''<section class="page-head">
  <img src="{IMG}{img}-sm.webp" alt="" aria-hidden="true">
  <div class="wrap"><p class="en">{en}</p><h1>{title}</h1><nav class="crumbs" aria-label="パンくずリスト">{cr}</nav></div>
</section>'''

def sec_head(no, en, title, intro="", center=False):
    i = f'<p class="intro">{intro}</p>' if intro else ""
    return f'<div class="sec-head{" center" if center else ""}"><span class="no" aria-hidden="true">{no}</span><p class="en">{en}</p><h2>{title}</h2>{i}</div>'

# ------------------------------------------------------------------ cards
def card(cid, title, summary, detail, photo, tag="", alt="", art=False, pos="50% 50%"):
    """Shared card. photo = base name in assets/img (cards use the -sm copy, the viewer the full photo)."""
    src = f"{IMG}{photo}.webp" if art else f"{IMG}{photo}-sm.webp"
    full = f"{IMG}{photo}.webp"
    tg = f'<span class="tag">{tag}</span>' if tag else ""
    sm = f'<p class="sum">{summary}</p>' if summary else ""
    return f'''<article class="card rv{" art" if art else ""}" id="{cid}" data-card data-photo="{full}" data-pos="{pos}" data-alt="{e(alt or title)}">
  <div class="ph"><img src="{src}" alt="{e(alt or title)}" loading="lazy" decoding="async" style="object-position:{pos}"></div>
  <div class="tx">{tg}<h3><button type="button" class="stretch" aria-haspopup="dialog">{title}</button></h3>{sm}</div>
  <span class="more" aria-hidden="true"></span>
  <div class="detail">{detail}</div>
</article>'''

def deck(name, cards, cols=3, cls="", vw=760, vh=780, mar="16/9", fit="cover"):
    return (f'<div class="deck cols-{cols} {cls}" data-deck="{e(name)}" data-vw="{vw}" data-vh="{vh}" data-mar="{mar}" data-fit="{fit}">'
            + "\n".join(cards) + "</div>")

def table(rows, headrow=None):
    th = ""
    if headrow:
        th = "<thead><tr>" + "".join(f"<th>{c}</th>" for c in headrow) + "</tr></thead>"
    trs = []
    for r in rows:
        name, *vals = r
        trs.append("<tr><th>" + name + "</th>" + "".join(f"<td>{v}</td>" for v in vals) + "</tr>")
    return f'<table class="tbl">{th}<tbody>{"".join(trs)}</tbody></table>'

def actions(*btns):
    return '<div class="actions">' + "".join(btns) + "</div>"

BOOK_BTN = f'<a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">{ICON["cal"]}WEB予約はこちら</a>'
TEL_BTN = f'<a class="btn btn-line" href="{TEL_LINK}">{ICON["tel"]}{TEL}</a>'
PRICE_BTN = '<a class="btn btn-line" href="price.html">料金表を見る</a>'

# ------------------------------------------------------------------ price data (from the current /price page, tax included)
PRICE = {
 "prosth": ("補綴", "Prosthodontics", [
    ("セラミックス", "77,000円", "132,000円"),
    ("ジルコニア", "77,000円", "132,000円"),
    ("ジルコニアボンド", "-", "154,000円")],
    ["インレー", "クラウン"],
    [("ファイバーコア", "22,000円"), ("仮歯", "5,500円"), ("プロビジョナルレストレーション", "11,000円")],
    "※保証期間：2年"),
 "white": ("ホワイトニング・PMTC", "Whitening &amp; PMTC", None, None, [
    ("ホワイトニング（ホーム）", "38,500円"), ("ホワイトニング（オフィス）", "38,500円"), ("ホワイトニング（デュアル）", "66,000円"),
    ("ラグジュアリークリーニング", "22,000円"), ("ブリリアントクリーニング", "16,500円"), ("リフレッシュクリーニング", "11,000円")], ""),
 "denture": ("義歯", "Dentures", None, None, [
    ("ノンクラスプデンチャー<small>1歯につき加算11,000円</small>", "132,000円～"), ("金属床義歯", "お問い合わせください")], ""),
 "implant": ("インプラント", "Implants", None, None, [
    ("インプラント（ストローマン社製）<small>診察・CT・手術費・フィクスチャー・投薬</small>", "275,000円"),
    ("アバットメント・上部構造（ジルコニア）<small>インプラントの保証期間：3年</small>", "165,000円"),
    ("プロビジョナルレストレーション", "22,000円"),
    ("ガイドデント<small>保証期間：7年追加</small>", "33,000円"),
    ("ソケットリフト", "55,000円"), ("サイナスリフト", "110,000円"), ("静脈内鎮静法", "110,000円"),
    ("指名料", "55,000円"), ("インプラント検診", "1歯：6,600円")],
    "※インプラント上部構造は、原則ジルコニアといたします。前歯部などでセラミックス系をご希望の場合は、別途ご相談のうえ仕様・費用が変更となる場合があります。"),
 "breath": ("口臭外来", "Breath Care", None, None, [
    ("口臭検査・唾液検査・バイオフィルム検査", "16,500円"), ("ブレスケアクリーニング", "5,500円")], ""),
 "dock": ("歯科ドッグ", "Dental Check", None, None, [
    ("ベーシックコース<small>口腔内診査・レントゲン検査（パノラマ・CT）・歯周病検査・口臭検査・咬合検査</small>", "33,000円"),
    ("バイオフィルム検査・口腔内染め出し・クリーニング", "22,000円"),
    ("RAYFace 審美治療シュミレーション", "22,000円")], ""),
}
INSURANCE = ('<p>初診時には初診料・レントゲン・各種検査料が発生します。自己負担の目安は4,000円〜程度、病状によって金額が変わります。</p>'
             '<p>正確な情報を取得・活用するため、マイナ保険証の利用にご協力をお願いいたします。</p>')

def price_html(key):
    t, en, grid, gh, rows, note = PRICE[key]
    out = ""
    if grid:
        out += table(grid, [""] + gh)
    if rows:
        out += table(rows)
    if note:
        out += f'<p class="note" style="margin-top:10px">{note}</p>'
    return out

# ------------------------------------------------------------------ treatment cards
def treatment_cards():
    return [
        card("care-general", "一般歯科・保険診療", "保険診療による一般歯科治療に対応しています。",
             f"<p>保険診療による一般歯科治療に対応しています。</p><h4>保険診療について</h4>{INSURANCE}"
             + actions(BOOK_BTN, TEL_BTN), "unit-window", "General"),
        card("care-prevent", "予防歯科・歯周病治療", "歯周病治療から日々の口腔ケアまで。",
             "<p>歯周病治療、予防歯科、口腔ケアに対応しています。歯科医としての経験をもとに、お口の健康をサポートします。</p>"
             f"<h4>クリーニング（PMTC）</h4>" + table(PRICE["white"][4][3:]) + '<p class="note">全て税込の価格です。</p>'
             + actions(BOOK_BTN, PRICE_BTN), "unit-light", "Prevention"),
        card("care-whitening", "ホワイトニング", "ホーム・オフィス・デュアルの3種類。",
             "<p>ご自宅で行うホーム、医院で行うオフィス、両方を組み合わせるデュアルからお選びいただけます。</p>"
             + table(PRICE["white"][4][:3]) + '<p class="note">全て税込の価格です。</p>' + actions(BOOK_BTN, PRICE_BTN),
             "unit-detail", "Whitening"),
        card("care-implant", "インプラント", "インプラントオペまで、女性歯科医が担当します。",
             "<p>インプラントの診察から手術（インプラントオペ）まで、女性歯科医である院長が担当します。ストローマン社製のインプラントを使用しています。</p>"
             + price_html("implant") + actions(BOOK_BTN, PRICE_BTN), "xray", "Implant"),
        card("care-esthetic", "補綴・義歯", "セラミックス、ジルコニア、ノンクラスプデンチャー。",
             "<p>セラミックスやジルコニアによるインレー・クラウン、ノンクラスプデンチャーなどの義歯に対応しています。</p>"
             "<h4>補綴</h4>" + price_html("prosth") + "<h4>義歯</h4>" + price_html("denture") + actions(BOOK_BTN, PRICE_BTN),
             "microscope", "Esthetic"),
        card("care-check", "口臭外来・歯科ドッグ", "検査で、お口の状態を総合的に。",
             "<h4>口臭外来</h4>" + price_html("breath") + "<h4>歯科ドッグ</h4>" + price_html("dock") + actions(BOOK_BTN, PRICE_BTN),
             "room", "Check-up"),
    ]

TOUR = [
    ("tour-lounge", "待合室", "Lounge", "hero-lounge", "白を基調とした、明るく落ち着いた待合室です。"),
    ("tour-chairs", "待合スペース", "Waiting", "lounge-chairs", "ゆったりと座れるチェアを配した待合スペースです。"),
    ("tour-sign", "エントランス", "Entrance", "logo-wall", "BLOOM ORAL CARE Tokyo のサインがお迎えします。"),
    ("tour-unit1", "診療室", "Treatment Room", "unit-window", "自然光が入る、開放的な診療室です。"),
    ("tour-unit2", "診療ユニット", "Dental Unit", "unit-light", "清潔に保たれた診療ユニットで診療を行います。"),
    ("tour-unit3", "診療ユニット（器具）", "Instruments", "unit-detail", "衛生管理を徹底した環境で診療を行います。"),
    ("tour-room", "診療スペース", "Room", "room", "落ち着いて診療を受けていただける空間です。"),
    ("tour-scope", "マイクロスコープ", "Microscope", "microscope", "拡大視野での診療に用いる機器です。"),
    ("tour-xray", "CT・パノラマX線撮影装置", "CT / X-ray", "xray", "インプラントの診察や歯科ドッグのレントゲン検査（パノラマ・CT）に用いる装置です。"),
]
def tour_cards():
    return [card(cid, t, "", f"<p>{d}</p>" + actions('<a class="btn btn-line" href="tour.html#videos">院内ツアー動画を見る</a>'), ph, en) for cid, t, en, ph, d in TOUR]

ART = {"prosth": "flower-5", "white": "flower-1", "denture": "flower-3", "implant": "flower-6", "breath": "flower-4", "dock": "flower-2"}
SUM = {"prosth": "セラミックス 77,000円〜", "white": "ホワイトニング 38,500円〜", "denture": "ノンクラスプデンチャー 132,000円〜",
       "implant": "インプラント 275,000円〜", "breath": "口臭検査 16,500円", "dock": "ベーシックコース 33,000円"}
def price_cards(keys):
    out = []
    for k in keys:
        t, en, *_ = PRICE[k]
        out.append(card(f"price-{k}", t, SUM[k], price_html(k) + '<p class="note">全て税込の価格です。</p>' + actions(BOOK_BTN, TEL_BTN),
                        ART[k], en, alt=f"{t}の料金", art=True))
    return out

NEWS = [("news-20260625", "2026.06.25", "Webサイト公開のお知らせ",
         "<p>このたび、当院の公式Webサイトを公開いたしました。</p><p>当サイトでは、診療内容や医院紹介、診療時間・アクセス情報などを掲載しております。また、お知らせや休診情報なども随時発信してまいります。</p>"
         "<p>患者さまにとって必要な情報を分かりやすくお届けし、安心してご来院いただけるよう、内容の充実に努めてまいります。</p><p>ぜひご覧いただき、ご活用ください。</p><p>今後ともどうぞよろしくお願いいたします。</p>")]
def news_list():
    items = "".join(f'''<li class="news-item rv" id="{cid}" data-card><time datetime="{d.replace('.', '-')}">{d}</time>
<h3><button type="button" class="stretch" aria-haspopup="dialog">{t}</button></h3><span class="more" aria-hidden="true"></span>
<div class="detail"><p class="note">{d}</p>{body}</div></li>''' for cid, d, t, body in NEWS)
    return f'<ul class="news-list" data-deck="お知らせ" data-vw="680" data-vh="620">{items}</ul>'

def hours_table():
    days = ["月", "火", "水", "木", "金", "土", "日・祝"]
    rows = [("10:00〜18:00", ["on", "on", "off", "on", "on", "on*", "off"])]
    th = "".join(f"<th scope=\"col\">{d}</th>" for d in days)
    tds = "".join('<td class="on" aria-label="診療">●</td>' if v == "on" else ('<td class="on" aria-label="16時まで">▲</td>' if v == "on*" else '<td class="off" aria-label="休診">／</td>') for v in rows[0][1])
    return (f'<table class="hours"><thead><tr><th scope="col">診療時間</th>{th}</tr></thead><tbody><tr><th scope="row">{rows[0][0]}</th>{tds}</tr></tbody></table>'
            '<p class="note" style="margin-top:8px">▲ 土曜は10:00〜16:00　休診日：日曜・水曜・祝日</p>')

def appoint_block():
    return f'''<div class="appoint rv"><img src="{IMG}unit-window-sm.webp" alt="" aria-hidden="true" loading="lazy">
  <div class="in"><div><p class="en">Appointment</p><h2>診察のご予約</h2>
  <p>診療時間：月 火 木 金 10:00〜18:00 ／ 土 10:00〜16:00<br>休診日：日曜・水曜・祝日</p></div>
  <div class="btns"><a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">{ICON["cal"]}WEB予約はこちら</a>
  <a class="tel" href="{TEL_LINK}">{ICON["tel"]}{TEL}</a></div></div></div>'''

def access_block():
    return f'''<div class="access">
  <div class="map rv"><iframe src="{MAP_EMBED}" title="BLOOM ORAL CARE Tokyo の地図" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  <div class="info rv">
    <dl><dt>医院名</dt><dd>{CLINIC}</dd><dt>所在地</dt><dd>{ZIP}<br>{ADDR}</dd><dt>最寄り駅</dt><dd>{STATION}</dd>
    <dt>電話</dt><dd><a href="{TEL_LINK}">{TEL}</a></dd><dt>休診日</dt><dd>日曜・水曜・祝日</dd></dl>
    {hours_table()}
    <div class="btns" style="margin-top:18px">{ext(MAP_LINK, "Googleマップで開く", "btn btn-line ext", "pin")}{BOOK_BTN}</div>
  </div>
</div>'''

DOC_CREDS = ["歯科医・歯学博士", "BLOOM ORAL CARE Tokyo　院長", "アニコム健康寿命延伸財団 代表理事",
             "東京科学大学（旧・東京医科歯科大学）非常勤講師　顎顔面補綴外来", "厚生労働省歯科医師臨床研修指導医",
             "日本アンチエイジング歯科学会理事・認定医", "美容口腔管理学会認定医", "日本歯科 TC 協会講師", "野菜ソムリエ協会認定・野菜ソムリエ"]
DOC_CAREER = [("2000年", "日本大学歯学部卒業"),
              ("2005年", "日本大学大学院歯学研究科（歯科臨床系専攻）修了、博士（歯学）取得"),
              ("2005～2009年", "東京医科歯科大学（現・東京科学大学）歯学部付属病院（回復系診療科）医員"),
              ("2009～2025年", "大手医療法人クリニック院長他、予防・審美歯科およびインプラント治療を中心に研鑽を積む。"),
              ("2025年9月", "一般財団法人 アニコム健康寿命延伸財団 代表理事就任。")]

def doctor_split(full=False):
    creds = DOC_CREDS if full else DOC_CREDS[:6]
    li = "".join(f"<li>{c}</li>" for c in creds)
    more = "" if full else '<a class="lnk" href="doctor.html">院長紹介を見る</a>'
    return f'''<div class="lead-split">
  <div class="pic rv"><img src="{IMG}doctor.webp" alt="BLOOM ORAL CARE Tokyo 院長 照山裕子" loading="lazy">
    <span class="fl" aria-hidden="true"><img src="{IMG}flower-1.webp" alt="" loading="lazy"></span></div>
  <div class="rv">
    <div class="doc-name"><span class="role">BLOOM ORAL CARE Tokyo　院長</span><strong>照山 裕子</strong><span class="roman">Yuko Teruyama</span></div>
    <ul class="creds">{li}</ul>{more}
  </div>
</div>'''

# ------------------------------------------------------------------ pages
TITLE_TAIL = "女性歯科医による、一般歯科治療・ホワイトニング・インプラント対応｜BLOOM ORAL CARE Tokyo"
pages = {}

hero_slides = [("hero-lounge", "白を基調とした明るい待合室"), ("unit-window", "自然光が入る診療室"), ("unit-light", "清潔な診療ユニット")]
slides = "".join(f'<div class="slide{" on" if i == 0 else ""}"><img src="{IMG}{p}.webp" alt="{a}" {"fetchpriority=\"high\"" if i == 0 else "loading=\"lazy\""} decoding="async"></div>'
                 for i, (p, a) in enumerate(hero_slides))
dots = "".join(f'<button type="button" aria-label="写真{i + 1}を表示" aria-current="{"true" if i == 0 else "false"}"></button>' for i in range(len(hero_slides)))

pages["index.html"] = (TITLE_TAIL,
 "歯学博士・照山裕子によるBLOOM ORAL CARE Tokyo。インプラントやインプラントオペをはじめ、歯周病治療・予防歯科・口腔ケアに対応。インプラントを女医が担当する歯科医院として、一人ひとりに寄り添った丁寧な診療をご提供します。",
 None, f'''<section class="hero" aria-label="メインビジュアル">
  <div class="visual">{slides}<div class="dots">{dots}</div></div>
  <div class="copy"><div class="wrap">
    <p class="eyebrow">BLOOM ORAL CARE Tokyo</p>
    <h1><span class="nw">徹底した</span><span class="nw">衛生環境下で、</span><br><span class="nw">最先端の</span><span class="nw">歯科医療を</span></h1>
    <p class="lead">品川駅港南口から徒歩6分。歯学博士・照山裕子が、インプラントから予防歯科まで丁寧に診療します。</p>
    <div class="ctas"><a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">{ICON["cal"]}WEB予約</a><a class="btn btn-ghost" href="{TEL_LINK}">{ICON["tel"]}{TEL}</a></div>
  </div></div>
  <div class="hero-hours"><div class="wrap"><b>Hours</b><span>月 火 木 金　10:00〜18:00</span><span>土　10:00〜16:00</span><span>休診　日曜・水曜・祝日</span></div></div>
</section>

<section class="sec" id="treatment">
  <div class="wrap">
    {sec_head("01", "Treatment", "診療案内", "一般歯科から予防、ホワイトニング、インプラントまで。カードを開くと内容と料金をご覧いただけます。")}
    {deck("診療案内", treatment_cards(), 3)}
  </div>
</section>

<section class="sec tint" id="doctor">
  <div class="wrap">
    {sec_head("02", "Doctor", "院長紹介")}
    {doctor_split()}
  </div>
</section>

<section class="sec" id="tour">
  <div class="wrap">
    {sec_head("03", "Clinic Tour", "院内ツアー", "患者さまに安心してお過ごしいただける院内をご紹介します。")}
    {deck("院内ツアー", tour_cards()[:6], 3, "small", vw=900, vh=720, mar="4/3")}
    <div class="sec-foot"><a class="lnk" href="tour.html">院内ツアーを見る（動画）</a></div>
  </div>
</section>

<section class="sec tint" id="price">
  <div class="wrap">
    {sec_head("04", "Price", "料金表", "自由診療の主な料金です。全て税込の価格となっております。")}
    {deck("料金表", price_cards(["implant", "white", "prosth", "dock"]), 4, "art-deck", vw=720, vh=760, mar="2.4/1", fit="contain")}
    <div class="sec-foot"><a class="lnk" href="price.html">料金表をすべて見る</a></div>
  </div>
</section>

<section class="sec" id="news">
  <div class="wrap">
    {sec_head("05", "News", "お知らせ")}
    {news_list()}
    <div class="sec-foot"><a class="lnk" href="news.html">お知らせ一覧</a></div>
  </div>
</section>

<section class="sec tint" id="access">
  <div class="wrap">
    {sec_head("06", "Access", "アクセス")}
    {access_block()}
    <div style="margin-top:clamp(36px,5vw,60px)">{appoint_block()}</div>
  </div>
</section>''')

pages["doctor.html"] = ("院長紹介｜" + TITLE_TAIL,
 "BLOOM ORAL CARE Tokyo院長・照山裕子のプロフィール。歯学博士・東京科学大学非常勤講師として、インプラント・インプラントオペをはじめ歯周病治療や予防歯科まで幅広く診療。インプラントを女医に相談したい方も安心してご来院いただけます。",
 [("index.html", "ホーム"), ("doctor.html", "院長紹介")],
 page_head("Doctor", "院長紹介", "lounge-chairs", [("index.html", "ホーム"), ("doctor.html", "院長紹介")]) + f'''
<section class="sec"><div class="wrap">{doctor_split(full=True)}</div></section>
<section class="sec tint"><div class="wrap">
  {sec_head("", "Career", "経歴")}
  <ol class="timeline">{"".join(f"<li class='rv'><b>{y}</b><span>{t}</span></li>" for y, t in DOC_CAREER)}</ol>
</div></section>
<section class="sec"><div class="wrap">{appoint_block()}</div></section>''',
 {"@context": "https://schema.org", "@type": "Person", "name": "照山裕子", "alternateName": "Yuko Teruyama", "jobTitle": "院長",
  "worksFor": {"@type": "Dentist", "name": CLINIC}, "alumniOf": "日本大学"})

pages["tour.html"] = ("院内ツアー｜" + TITLE_TAIL,
 "品川駅近くのBLOOM ORAL CARE Tokyoの院内ツアー。インプラントオペにも対応した清潔で衛生管理を徹底した診療環境をご紹介します。インプラントを女医が担当する安心できる歯科医院をぜひご覧ください。",
 [("index.html", "ホーム"), ("tour.html", "院内ツアー")],
 page_head("Clinic Tour", "院内ツアー", "unit-light", [("index.html", "ホーム"), ("tour.html", "院内ツアー")]) + f'''
<section class="sec" id="videos"><div class="wrap">
  {sec_head("01", "Movie", "院内紹介・設備紹介", "患者さまに安心してお過ごしいただける院内をご紹介します。")}
  <div class="video-grid">
    <figure class="rv"><video controls playsinline preload="none" poster="{IMG}hero-lounge-sm.webp"><source src="assets/video/tour-clinic.mp4" type="video/mp4"></video><figcaption><span>01</span>院内紹介</figcaption></figure>
    <figure class="rv"><video controls playsinline preload="none" poster="{IMG}logo-wall-sm.webp"><source src="assets/video/tour-equipment.mp4" type="video/mp4"></video><figcaption><span>02</span>設備・機器紹介</figcaption></figure>
  </div>
</div></section>
<section class="sec tint"><div class="wrap">
  {sec_head("02", "Photo", "院内の様子")}
  {deck("院内ツアー", tour_cards(), 3, "small", vw=900, vh=720, mar="4/3")}
</div></section>
<section class="sec"><div class="wrap">{appoint_block()}</div></section>''')

price_lists = "".join(f'<section class="rv"><h3>{PRICE[k][0]}<span>{PRICE[k][1]}</span></h3>{price_html(k)}</section>' for k in ["prosth", "white", "denture", "implant", "breath", "dock"])
pages["price.html"] = ("料金表｜" + TITLE_TAIL,
 "BLOOM ORAL CARE Tokyoの料金表です。インプラントやインプラントオペをはじめ、歯周病治療や予防歯科などの費用をご案内。インプラントを女医に相談したい方も安心してご検討いただけます。",
 [("index.html", "ホーム"), ("price.html", "料金表")],
 page_head("Price", "料金表", "unit-detail", [("index.html", "ホーム"), ("price.html", "料金表")]) + f'''
<section class="sec"><div class="wrap">
  {sec_head("01", "Insurance", "保険診療")}
  <div class="callout rv">{INSURANCE}</div>
</div></section>
<section class="sec tint"><div class="wrap">
  {sec_head("02", "Self-pay", "自由診療", "全て税込の価格となっております。カードを開くと項目ごとの料金をご覧いただけます。")}
  {deck("自由診療の料金", price_cards(["implant", "white", "prosth", "denture", "breath", "dock"]), 3, "art-deck", vw=720, vh=780, mar="2.4/1", fit="contain")}
</div></section>
<section class="sec"><div class="wrap">
  {sec_head("03", "Price List", "料金一覧")}
  <div class="price-list">{price_lists}</div>
  <p class="note" style="margin-top:24px">全て税込の価格となっております。</p>
</div></section>''')

pages["about.html"] = ("医院情報｜" + TITLE_TAIL,
 "品川駅近くのBLOOM ORAL CARE Tokyoについてご紹介します。インプラント・インプラントオペから歯周病治療、予防歯科まで幅広く対応。インプラントを女医が担当し、安心・安全な歯科医療をご提供します。",
 [("index.html", "ホーム"), ("about.html", "医院情報")],
 page_head("About", "医院情報", "hero-lounge", [("index.html", "ホーム"), ("about.html", "医院情報")]) + f'''
<section class="sec" id="access"><div class="wrap">
  {sec_head("01", "Access", "医院情報・アクセス")}
  {access_block()}
</div></section>
<section class="sec tint"><div class="wrap">{appoint_block()}</div></section>''')

pages["recruit.html"] = ("採用情報｜" + TITLE_TAIL,
 "BLOOM ORAL CARE Tokyoの採用情報。インプラント・インプラントオペを含む幅広い診療に携わりながら、専門性を高められる環境です。女医院長のもと、患者さまに寄り添う歯科医療を一緒に提供しませんか。",
 [("index.html", "ホーム"), ("recruit.html", "採用情報")],
 page_head("Recruit", "採用情報", "unit-window", [("index.html", "ホーム"), ("recruit.html", "採用情報")]) + f'''
<section class="sec"><div class="wrap">
  <div class="callout rv"><p>現在募集しておりません。</p></div>
</div></section>''')

pages["contact.html"] = ("お問い合わせ｜" + TITLE_TAIL,
 "BLOOM ORAL CARE Tokyoへのお問い合わせ。診察のご予約はWEB予約またはお電話（03-6803-7570）で承ります。",
 [("index.html", "ホーム"), ("contact.html", "お問い合わせ")],
 page_head("Contact", "お問い合わせ", "logo-wall", [("index.html", "ホーム"), ("contact.html", "お問い合わせ")]) + f'''
<section class="sec"><div class="wrap">
  {appoint_block()}
</div></section>
<section class="sec tint"><div class="wrap">
  {sec_head("", "Form", "お問い合わせフォーム", "診察のご予約は、WEB予約またはお電話をご利用ください。")}
  <p class="notice rv">このページは提案用のプレビューです。フォームの送信機能は未接続のため、送信はできません。正式公開時に送信先を設定します。</p>
  <form class="form rv" onsubmit="return false" aria-describedby="form-note">
    <label>お名前<span><span class="req">必須</span></span><input type="text" name="name" autocomplete="name" required></label>
    <label>メールアドレス<span><span class="req">必須</span></span><input type="email" name="email" autocomplete="email" required></label>
    <label>電話番号<span><span class="opt">任意</span></span><input type="tel" name="tel" autocomplete="tel"></label>
    <label>郵便番号<span><span class="opt">任意</span></span><input type="text" name="zip" autocomplete="postal-code"></label>
    <label>住所<span><span class="opt">任意</span></span><input type="text" name="address" autocomplete="street-address"></label>
    <label>お問い合わせ内容<span><span class="opt">任意</span></span><textarea name="message" rows="6"></textarea></label>
    <label class="chk"><input type="checkbox" name="agree" required><span><a href="privacy.html">個人情報保護方針</a>に同意する</span></label>
    <p id="form-note" class="note">送信機能は正式公開時に接続します。</p>
    <div><button class="btn btn-brand" type="submit" disabled aria-disabled="true">送信する（未接続）</button></div>
  </form>
</div></section>''')

pages["news.html"] = ("お知らせ｜" + CLINIC, "BLOOM ORAL CARE Tokyoからのお知らせ。休診情報や医院からのご案内を掲載します。",
 [("index.html", "ホーム"), ("news.html", "お知らせ")],
 page_head("News", "お知らせ", "lounge-chairs", [("index.html", "ホーム"), ("news.html", "お知らせ")]) + f'''
<section class="sec"><div class="wrap">{news_list()}</div></section>''')

PRIVACY = (ROOT / "tools/privacy.html").read_text(encoding="utf-8")
pages["privacy.html"] = ("個人情報保護方針｜" + TITLE_TAIL, "BLOOM ORAL CARE Tokyoの個人情報保護方針（プライバシーポリシー）です。",
 [("index.html", "ホーム"), ("privacy.html", "個人情報保護方針")],
 page_head("Privacy", "個人情報保護方針", "room", [("index.html", "ホーム"), ("privacy.html", "個人情報保護方針")])
 + f'<section class="sec"><div class="wrap"><div class="prose">{PRIVACY}</div></div></section>')

pages["404.html"] = ("ページが見つかりません｜" + CLINIC, "お探しのページは見つかりませんでした。", None,
 page_head("404", "ページが見つかりません", "hero-lounge", [("index.html", "ホーム"), ("404.html", "404")])
 + '<section class="sec"><div class="wrap"><p>お探しのページは移動または削除された可能性があります。</p><a class="btn btn-brand" href="index.html">トップページへ</a></div></section>')

for name, (title, desc, crumbs, body, *extra) in pages.items():
    nav_key = "index.html#treatment" if False else name
    html_out = head(name, title, desc, crumbs, extra[0] if extra else None) + header(nav_key) + body + footer()
    (ROOT / name).write_text(html_out, encoding="utf-8")

# extensionless links of the current site keep working (/doctor -> doctor.html is served by GitHub Pages)
urls = [p for p in pages if p != "404.html"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE_URL}{'' if p == 'index.html' else p}</loc></url>\n" for p in urls) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\n" + ("Disallow: /\n" if PREVIEW else f"Allow: /\nSitemap: {SITE_URL}sitemap.xml\n"), encoding="utf-8")
print("built", len(pages), "pages", "(preview, noindex)" if PREVIEW else "(live)")
