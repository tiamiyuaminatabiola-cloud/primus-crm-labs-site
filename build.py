"""Builds the Primus CRM Labs website pages.

Edit the content below, then run:  python3 build.py
Each page is written to the project root (index.html, services.html, ...).
"""

SITE = {
    "email": "Abiolatiamiyu048@gmail.com",
    "phone_display": "+234 916 566 7281",
    "whatsapp": "https://wa.me/2349165667281",
    "calendar_id": "DmfSsKg5K7n6U64zwIs6",
    # Paste your profile links here. Empty ones are hidden on the site.
    "social": {
        "linkedin": "https://www.linkedin.com/in/abiolatiamiyu/",
        "instagram": "https://www.instagram.com/beewealth_08/",
        "facebook": "https://www.facebook.com/profile.php?id=61570107891603",
    },
}

NAV = [
    ("index", "/", "Home"),
    ("services", "/services", "Services"),
    ("work", "/work", "Work"),
    ("reviews", "/reviews", "Reviews"),
    ("pricing", "/pricing", "Packages"),
    ("about", "/about", "About"),
]

ICONS = {
    "linkedin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zM9.5 9.75h3.8v1.5h.05c.53-1 1.83-1.75 3.4-1.75 3.6 0 4.25 2.2 4.25 5.1v6.15h-4v-5.45c0-1.3-.02-3-1.85-3-1.85 0-2.13 1.4-2.13 2.9v5.55h-3.52z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4zm0 7.75a3.05 3.05 0 1 1 0-6.1 3.05 3.05 0 0 1 0 6.1zM17 5.85a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2zM21.9 7.9c-.06-1.3-.35-2.45-1.3-3.4S18.5 3.26 17.2 3.2C15.86 3.12 8.14 3.12 6.8 3.2 5.5 3.26 4.36 3.55 3.4 4.5S2.16 6.6 2.1 7.9c-.08 1.34-.08 6.86 0 8.2.06 1.3.35 2.45 1.3 3.4s2.1 1.24 3.4 1.3c1.34.08 9.06.08 10.4 0 1.3-.06 2.45-.35 3.4-1.3s1.24-2.1 1.3-3.4c.08-1.34.08-6.86 0-8.2zm-2.2 9.86a2.75 2.75 0 0 1-1.55 1.55c-1.07.43-3.62.33-4.8.33-1.2 0-3.74.1-4.8-.33a2.75 2.75 0 0 1-1.55-1.55c-.43-1.07-.33-3.62-.33-4.8s-.1-3.74.33-4.8A2.75 2.75 0 0 1 7.35 4.6c1.07-.43 3.62-.33 4.8-.33 1.2 0 3.74-.1 4.8.33a2.75 2.75 0 0 1 1.55 1.55c.43 1.07.33 3.62.33 4.8s.1 3.74-.33 4.8z"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.87.25-1.46 1.5-1.46h1.6V4.45c-.28-.04-1.22-.12-2.32-.12-2.3 0-3.88 1.4-3.88 3.98v2.2H7.8v3h2.6V21z"/></svg>',
}
SOCIAL_NAMES = {"linkedin": "LinkedIn", "instagram": "Instagram", "facebook": "Facebook"}


def socials(cls="socials"):
    items = [
        f'<a href="{url}" target="_blank" rel="noopener" aria-label="Primus CRM Labs on {SOCIAL_NAMES[k]}">{ICONS[k]}</a>'
        for k, url in SITE["social"].items() if url
    ]
    return f'<div class="{cls}">{"".join(items)}</div>' if items else ""


def header(active):
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{href}"{cur if key == active else ""}>{label}</a>'
        for key, href, label in NAV if key != "index"
    )
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="wrap nav__inner">
    <a href="/" class="nav__logo" aria-label="Primus CRM Labs home"><img src="/assets/img/logo-light.png" alt="Primus CRM Labs" width="166" height="52"></a>
    <nav class="nav__links" aria-label="Main">{links}</nav>
    <a href="/contact" class="btn btn--primary btn--sm">Book a free call</a>
    <button class="nav__toggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span><span></span></button>
  </div>
  <div class="mobile-menu" id="mobile-menu" hidden>
    {"".join(f'<a href="{href}">{label}</a>' for key, href, label in NAV)}
    <a href="/contact">Contact</a>
    <a href="/contact" class="btn btn--primary">Book a free call</a>
  </div>
</header>"""


def footer():
    return f"""<section class="cta-band">
  <div class="wrap cta-band__inner">
    <div>
      <h2>Ready to stop losing <em>leads?</em></h2>
      <p>Book a free 30-minute strategy call. You'll leave with a clear plan, whether you work with us or not.</p>
    </div>
    <a href="/contact" class="btn btn--primary">Book my free call</a>
  </div>
</section>
<footer class="footer">
  <div class="wrap footer__grid">
    <div class="footer__brand">
      <img src="/assets/img/logo-light.png" alt="Primus CRM Labs" width="150" height="47">
      <p>GoHighLevel CRM &amp; automation systems that turn enquiries into booked clients.</p>
      {socials("socials socials--footer")}
    </div>
    <nav class="footer__col" aria-label="Pages">
      <h3>Pages</h3>
      {"".join(f'<a href="{href}">{label}</a>' for key, href, label in NAV)}
      <a href="/contact">Contact</a>
    </nav>
    <nav class="footer__col" aria-label="Services">
      <h3>Services</h3>
      <a href="/services#crm">CRM &amp; pipelines</a>
      <a href="/services#funnels">Funnels &amp; landing pages</a>
      <a href="/services#automation">Workflow automation</a>
      <a href="/services#ai">AI receptionist &amp; chat</a>
      <a href="/services#booking">Booking &amp; payments</a>
      <a href="/services#care">System care</a>
    </nav>
    <div class="footer__col">
      <h3>Get in touch</h3>
      <a href="mailto:{SITE['email']}">{SITE['email']}</a>
      <a href="{SITE['whatsapp']}" target="_blank" rel="noopener">WhatsApp · {SITE['phone_display']}</a>
      <a href="/contact">Book a strategy call</a>
    </div>
    <nav class="footer__col footer__follow" aria-label="Social media">
      <h3>Follow us</h3>
      {"".join(f'<a href="{url}" target="_blank" rel="noopener">{ICONS[k]}<span>{SOCIAL_NAMES[k]}</span></a>' for k, url in SITE["social"].items() if url)}
    </nav>
  </div>
  <div class="wrap footer__bottom">
    <p>© <span id="year">2026</span> Primus CRM Labs. All rights reserved.</p>
    <a href="/privacy">Privacy policy</a>
  </div>
</footer>
<a href="/contact" class="sticky-cta">Book a free call</a>
<dialog class="lightbox" aria-label="Review full size"><button class="lightbox__close" aria-label="Close">×</button><img src="" alt=""></dialog>"""


WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3.2 28.8l7.1-1.8c1.8 1 3.8 1.5 5.8 1.5 7 0 12.7-5.7 12.7-12.7S23 3 16 3zm0 23.2c-1.9 0-3.7-.5-5.3-1.4l-.4-.2-4.2 1.1 1.1-4.1-.3-.4c-1-1.6-1.6-3.5-1.6-5.5C5.3 9.8 10.1 5.1 16 5.1s10.6 4.7 10.6 10.6S21.9 26.2 16 26.2zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1c-.3-.2-1.3-.5-2.5-1.6-.9-.8-1.6-1.9-1.7-2.2s0-.5.1-.6l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.2 1.1-1.2 2.8 1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.7 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5-.1-.2-.3-.3-.7-.4z"/></svg>'


def wa_widget():
    msg = "Hi Abiola, I found Primus CRM Labs on your website and I'd like to chat about my CRM and automation."
    from urllib.parse import quote
    href = SITE["whatsapp"] + "?text=" + quote(msg)
    return f"""<div class="wa" id="wa">
  <div class="wa__card" id="wa-card" role="dialog" aria-label="Chat with Abiola on WhatsApp" hidden>
    <div class="wa__head">
      <img src="/assets/img/abiola-square.webp" alt="" width="44" height="44">
      <div><strong>Abiola · Primus CRM Labs</strong><span>Usually replies within a few hours</span></div>
      <button type="button" class="wa__close" id="wa-close" aria-label="Close chat">×</button>
    </div>
    <div class="wa__body">
      <p class="wa__bubble">Hi there 👋<br>Have a question about GoHighLevel, funnels or automations? Send me a message and I'll get back to you.</p>
    </div>
    <a class="wa__start" href="{href}" target="_blank" rel="noopener">{WA_ICON}Start chat on WhatsApp</a>
  </div>
  <button type="button" class="wa__btn" id="wa-btn" aria-expanded="false" aria-controls="wa-card" aria-label="Chat with us on WhatsApp">{WA_ICON}</button>
</div>"""


def page(key, title, desc, body, extra_scripts=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://primus-crm-labs.vercel.app/assets/img/og-image.png">
<link rel="icon" type="image/png" href="/assets/img/favicon.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
{header(key)}
<main id="main">
{body}
</main>
{footer()}
{wa_widget()}
{extra_scripts}<script src="/main.js" defer></script>
</body>
</html>
"""


def page_hero(eyebrow, title, sub):
    return f"""<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{title}</h1>
    <p class="lead">{sub}</p>
  </div>
</section>"""


# ---------- Shared content ----------

SERVICES = [
    ("crm", "CRM &amp; pipelines", '<path d="M4 6h16M4 12h10M4 18h6"/>',
     "Every lead tracked from first enquiry to paying client, with clear stages and nothing lost.",
     ["Pipeline stages built around how you sell", "Contact records, tags and custom fields", "Lead source tracking", "Dashboards that show what's working"]),
    ("funnels", "Funnels &amp; landing pages", '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/>',
     "Fast, mobile-first pages built to turn visitors into booked calls and sign-ups.",
     ["Websites, sales pages and lead pages", "Forms and surveys connected to your CRM", "Copy structured to convert", "Mobile-first and fast-loading"]),
    ("automation", "Workflow automation", '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.3 11l7.4-3.8M8.3 13l7.4 3.8"/>',
     "Instant replies, missed-call text-back, nurture sequences and reminders that run on their own.",
     ["Instant SMS and email replies to new leads", "Missed-call text-back", "Nurture and re-engagement sequences", "Internal alerts so you never miss a hot lead"]),
    ("ai", "AI receptionist &amp; chat", '<path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><circle cx="12" cy="12" r="5"/>',
     "AI that answers questions, qualifies leads and books appointments, day or night.",
     ["Website chat and conversation AI", "Answers FAQs in your brand voice", "Qualifies leads before they reach you", "Books straight into your calendar"]),
    ("booking", "Booking &amp; payments", '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
     "Calendars, invoices, Stripe and payment links that take bookings and money without the back-and-forth.",
     ["Booking calendars with confirmations and reminders", "No-show reduction sequences", "Stripe, invoices and payment links", "Packages and session tracking"]),
    ("care", "System care", '<path d="M12 3l7 4v5c0 4.5-3 8-7 9-4-1-7-4.5-7-9V7z"/>',
     "Monthly checks, fixes and improvements, so your system keeps working as you grow.",
     ["Monthly health checks", "Fixes and updates when things change", "New automations as you grow", "Priority support"]),
]


def service_cards(link=True):
    out = []
    for sid, name, icon, desc, _ in SERVICES:
        href = f' href="/services#{sid}"' if link else ""
        tag = "a" if link else "article"
        out.append(f"""<{tag} class="card{' card--link' if link else ''}"{href}>
        <div class="card__icon" aria-hidden="true"><svg viewBox="0 0 24 24">{icon}</svg></div>
        <h3>{name}</h3>
        <p>{desc}</p>
      </{tag}>""")
    return "\n".join(out)


LC = "https://sites.leadconnectorhq.com/preview/"

# (filter key, type tag, name, description, live url, display host, image or None)
WORK = [
    ("finance", "Website, forms and automations", "Next Key Mortgage", "Loan pages, a pre-qualification form for every loan program and application workflows that route, chase documents and alert loan officers.", "https://nextkeymortgage.com", "/assets/work/next-key-mortgage/01-website-loan-options.webp", "/work/next-key-mortgage"),
    ("realestate", "Product website", "Oculis AI", "Product site for an AI platform for real estate brokers and landlords, built for clarity and sign-ups.", LC + "MftTwE0OdgRvpvO3CXvr", None),
    ("agencies", "Agency website", "Corevo Digital", "Full agency website in GoHighLevel that presents services clearly and sends every enquiry into the CRM.", LC + "rY9Ne1rFYK6U04m2paai", None),
    ("health", "Sales page and booking", "Bloom Into Balance", "Sales page, booking calendars, intake forms and session-package automations for a health coach.", "https://sales.bloomintobalancecoaching.com/", None),
    ("finance", "Lead page and follow-up", "Emergency Credit Fix", "Lead page with free-trial sign-up, client intake and automated follow-up for a US credit repair company.", "https://emergencycreditfix.com/emergency-credit-fix-page", None),
    ("health", "Website and enquiries", "EverHeart Senior Living", "Website and enquiry system for a senior living home that turns family enquiries into booked tours.", "https://everheartseniorliving.com/home-page", None),
    ("realestate", "Project site and checkout", "Valid Homes", "Project site with a numbered raffle, checkout and supporter journey for a Catskills retreat.", "https://www.validhomesny.com/", None),
    ("home", "Service website", "Carter's Air Conditioning", "HVAC service website built to turn local searches into quote requests and phone calls.", LC + "nOnRJuaTsviugSL6ORfq", None),
    ("home", "Booking website", "1 Cleaning Company", "Cleaning company website with a clear path from first visit to booked clean.", "https://1cleaningcompanycom.com/main-page", None),
    ("coaches", "Three-page website", "Coach Leon's High Performance Academy", "Leadership and sales training site with separate pages for CEOs, leadership teams and sales teams.", LC + "FyKEylSkQWU8uwIq1O8B", None),
    ("creative", "Studio website", "Little Moments by Felicia", "Newborn, family and maternity photography studio site in Gothenburg, built to turn visits into bookings.", LC + "fbPyrXey8D2ikf2ENkre", None),
    ("health", "Landing page funnel", "Persuasion Experience", "Patient-acquisition funnel for chiropractors with one clear promise and a free-consultation call to action.", LC + "WrXS1oxYggBGsa2zSR50", None),
    ("coaches", "Coaching website", "Mind Body Wealth", "Coaching program site that explains the offer simply and leads visitors to book a call with the coach.", LC + "lXc0Ffd3I1WfUTi8xgi7", None),
    ("automations", "Reactivation workflow", "6-month client reactivation", "Seasonal Spring, Summer, Thanksgiving and Christmas branches, each with an email and SMS, to win back former clients.", "/assets/work/reactivation-workflow.png", "/assets/work/reactivation-workflow.png"),
    ("automations", "Lead magnet workflow", "Checklist follow-up", "Checklist form submitted, download sent by email, then a timed follow-up that moves the lead towards booking.", "/assets/work/checklist-workflow.png", "/assets/work/checklist-workflow.png"),
]

WORK_FILTERS = [
    ("all", "All work"), ("home", "Home services"), ("realestate", "Real estate"),
    ("finance", "Finance"), ("health", "Health"), ("coaches", "Coaches"),
    ("agencies", "Agencies"), ("creative", "Creative"), ("automations", "Automations"),
]


def _host(url):
    if url.startswith("/"):
        return "app.gohighlevel.com  ·  workflow builder"
    return url.split("//", 1)[1].split("/", 1)[0].replace("www.", "")


def _shot(url, img):
    if img:
        return img
    from urllib.parse import quote
    return "https://s.wordpress.com/mshots/v1/" + quote(url, safe="") + "?w=1200&h=750"


def work_cards(items):
    out = []
    for key, tag, name, desc, url, img, *rest in items:
        case = rest[0] if rest else None
        is_flow = url.startswith("/")
        link = "View workflow" if is_flow else "Live preview"
        ext = "" if is_flow else ' target="_blank" rel="noopener"'
        frame_href, frame_ext = (case, "") if case else (url, ext)
        chips = f'<span class="wk__chip">{tag}</span>' + ('<span class="wk__chip wk__chip--case">Case study</span>' if case else "")
        if case:
            links = f'<a href="{case}">Read case study</a><a href="{url}"{ext}>Open site ↗</a>'
        else:
            links = f'<a href="{url}"{ext}>{link}</a>' + ('' if is_flow else f'<a href="{url}"{ext}>Open site ↗</a>')
        out.append(f"""<article class="wk" data-cat="{key}">
        <a class="wk__frame" href="{frame_href}"{frame_ext} aria-label="{'Case study' if case else link}: {name}">
          <span class="wk__bar"><i></i><i></i><i></i><span class="wk__url">{_host(url)}</span></span>
          <span class="wk__shot{' wk__shot--flow' if is_flow else ''}"><img src="{_shot(url, img)}" alt="Screenshot of {name}" loading="lazy" width="1200" height="750"></span>
        </a>
        <div class="wk__chips">{chips}</div>
        <h3>{name}</h3>
        <p>{desc}</p>
        <div class="wk__links">{links}</div>
      </article>""")
    return "\n".join(out)


def work_filters():
    btns = "".join(
        f'<button type="button" class="wf__btn{" is-active" if k == "all" else ""}" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{label}</button>'
        for k, label in WORK_FILTERS)
    return f'<div class="wf" role="group" aria-label="Filter projects">{btns}</div>'


REVIEWS = [
    ("gholman73", 1052, 719, "Working with this team has been a genuinely great experience from start to finish."),
    ("wendelswars", 1100, 640, "She went beyond with her work. I'd recommend her for anyone looking to get their website funnel done."),
    ("oliverpaull", 1091, 729, "Exceptional work and delivered the project on time and better than I expected."),
    ("littlemomentsby", 1066, 608, "Beyond happy, hired her every week. Quick, helpful and the best I've worked with on Fiverr."),
    ("bloom0511-1", 1100, 584, "Super attentive and very thorough. Very happy with the work."),
    ("roelguerra", 1073, 516, "Will continue to work with you. You've been amazing."),
    ("bloom0511-2", 1068, 607, "Wonderful work. Definitely would hire again."),
    ("benedictamuzu", 999, 561, "Great work."),
]


def review_shots(items):
    return "\n".join(
        f'<button class="review" data-full="/assets/reviews/{k}.webp"><img src="/assets/reviews/{k}.webp" alt="5-star review from {k.split("-")[0]}: {quote}" loading="lazy" width="{w}" height="{h}"></button>'
        for k, w, h, quote in items)


VIDEO_REVIEWS = """<div class="videos">
      <figure class="video-card">
        <video controls preload="none" playsinline poster="/assets/video/review-washup.jpg" aria-label="Video review from Wash Up Exterior Care"><source src="/assets/video/review-washup.mp4" type="video/mp4"></video>
        <figcaption><strong>Video review</strong> · Wash Up Exterior Care</figcaption>
      </figure>
      <figure class="video-card">
        <video controls preload="none" playsinline poster="/assets/video/review-client-1.jpg" aria-label="Video review from a client"><source src="/assets/video/review-client-1.mp4" type="video/mp4"></video>
        <figcaption><strong>Video review</strong> · Client</figcaption>
      </figure>
    </div>"""

WORKFLOW_DEMO = """<section class="section section--tint">
  <div class="wrap split">
    <div class="split__media">
      <video controls preload="none" playsinline poster="/assets/video/workflow-demo.jpg" aria-label="Walkthrough of a client workflow in GoHighLevel"><source src="/assets/video/workflow-demo.mp4" type="video/mp4"></video>
    </div>
    <div class="split__copy">
      <p class="eyebrow">Automation in action</p>
      <h2>See a real <em>client workflow.</em></h2>
      <p>A coaching practice needed client records to update on their own as sessions were completed. This workflow tracks every package (3, 4, 10 and 12 sessions) and updates each contact automatically, so nothing slips through and no one has to do it by hand.</p>
      <a href="/contact" class="btn btn--primary">I want a system like this</a>
    </div>
  </div>
</section>"""

PROCESS = """<ol class="steps">
      <li><span class="steps__n">1</span><h3>Strategy call</h3><p>We map how leads reach you today, where they drop off and what a good result looks like.</p></li>
      <li><span class="steps__n">2</span><h3>Clear plan</h3><p>You get a one-page plan with what we'll build, the timeline and milestones. No surprises.</p></li>
      <li><span class="steps__n">3</span><h3>Build &amp; test</h3><p>We build your CRM, pages and automations, then test every form, booking and message end to end.</p></li>
      <li><span class="steps__n">4</span><h3>Launch &amp; support</h3><p>We go live, train you and your team, and keep improving the system with you.</p></li>
    </ol>"""

FAQ = [
    ("Do you only work with GoHighLevel?", "No. GoHighLevel is our specialty, but we also build and fix websites on Wix, WordPress, Webflow and Framer, and work with CRMs like HubSpot, Salesforce, Zoho, Keap, Pipedrive, ActiveCampaign, Monday CRM and HoneyBook. If your business already runs on another platform, we can improve what you have, connect it to GoHighLevel or help you migrate, whichever serves you best."),
    ("Do I need a GoHighLevel account?", "Yes. We can set one up for you or work inside your existing account. Either way, you own the account and everything we build in it."),
    ("How long does a build take?", "Most systems take 1 to 3 weeks, depending on scope. You get a clear timeline before we start."),
    ("How do payments work?", "We work in milestones, so you pay in stages as each part is approved. Most projects start with a deposit."),
    ("Do you work with clients in my time zone?", "Yes. We work with businesses across the US, UK and Europe and schedule calls at times that suit you. Most updates happen by email or chat, so time differences never slow you down."),
    ("Can you work with the tools I already use?", "Usually, yes. We connect GoHighLevel with tools like Stripe, Zapier, Make, n8n, Google Calendar and more, so your system fits how you already work."),
    ("Do you run ads?", "We focus on what happens after someone becomes a lead: the pages, follow-up and booking that turn ad spend into clients. If you need ads, we're happy to work alongside your ads partner."),
]


def faq_block(items):
    return '<div class="faq">' + "".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


PLANS = """<div class="grid grid--3 plans">
      <article class="plan">
        <h3>Lead Capture</h3>
        <p class="plan__for">For businesses losing leads to slow replies.</p>
        <ul><li>Lead capture pages &amp; forms</li><li>Instant SMS &amp; email replies</li><li>Missed-call text-back</li><li>CRM pipeline setup</li></ul>
        <a href="/contact" class="btn btn--ghost-light">Get my quote</a>
      </article>
      <article class="plan plan--featured">
        <span class="plan__badge">Most popular</span>
        <h3>Full Client System</h3>
        <p class="plan__for">For businesses ready to automate from lead to paying client.</p>
        <ul><li>Everything in Lead Capture</li><li>Booking calendars &amp; reminders</li><li>Follow-up &amp; nurture automations</li><li>Payments, invoices &amp; AI receptionist</li></ul>
        <a href="/contact" class="btn btn--primary">Get my quote</a>
      </article>
      <article class="plan">
        <h3>System Care</h3>
        <p class="plan__for">For businesses that want their system looked after.</p>
        <ul><li>Updates &amp; fixes every month</li><li>Speed &amp; workflow checks</li><li>New automations as you grow</li><li>Priority support</li></ul>
        <a href="/contact" class="btn btn--ghost-light">Get my quote</a>
      </article>
    </div>"""

# ---------- Pages ----------

pages = {}

pages["index"] = page("index",
    "Primus CRM Labs | GoHighLevel CRM &amp; Automation for Service Businesses",
    "Primus CRM Labs builds GoHighLevel systems that capture every enquiry, follow up in seconds and fill your calendar. Book a free strategy call.",
    f"""<section class="hero">
  <div class="wrap hero__grid">
    <div class="hero__copy">
      <p class="eyebrow">GoHighLevel CRM &amp; Automation Systems</p>
      <h1>Stop losing leads you <em>already paid for.</em></h1>
      <p class="lead">We build GoHighLevel systems that capture every enquiry, reply in seconds and fill your calendar, so you can focus on serving clients, not chasing them.</p>
      <div class="hero__ctas">
        <a href="/contact" class="btn btn--primary">Book a free strategy call</a>
        <a href="/work" class="btn btn--ghost">See our work</a>
      </div>
      <ul class="hero__proof">
        <li><span class="stars" aria-hidden="true">★★★★★</span> 5-star client reviews</li>
        <li>Clients in the US, UK &amp; Europe</li>
        <li>You own every account we build</li>
      </ul>
    </div>
    <div class="hero__visual" aria-label="Example of an automated lead flow">
      <div class="flow">
        <div class="flow__head"><img src="/assets/img/mark-light.png" alt="" width="22" height="24"><span>Live lead flow</span><span class="flow__dot"></span></div>
        <ol class="flow__steps">
          <li class="flow__step"><span class="flow__time">0:00</span><div><strong>New enquiry</strong><small>Website form · Sarah M.</small></div></li>
          <li class="flow__step"><span class="flow__time">0:04</span><div><strong>Instant text &amp; email sent</strong><small>"Hi Sarah, thanks for reaching out…"</small></div></li>
          <li class="flow__step"><span class="flow__time">0:05</span><div><strong>Added to pipeline</strong><small>Stage: New lead → Contacted</small></div></li>
          <li class="flow__step flow__step--win"><span class="flow__time">2:41</span><div><strong>Call booked</strong><small>Thu, 10:30 AM · reminders scheduled</small></div></li>
        </ol>
        <p class="flow__note">Example of a system we build. No staff needed.</p>
      </div>
    </div>
  </div>
</section>

<section class="strip" aria-label="Industries we serve">
  <div class="wrap">
    <p class="strip__label">Built for service businesses</p>
    <ul class="strip__list"><li>Coaches &amp; consultants</li><li>Clinics &amp; med spas</li><li>Credit repair &amp; finance</li><li>HVAC &amp; home services</li><li>Cleaning companies</li><li>Senior living &amp; care</li><li>Real estate</li><li>Photographers</li><li>Agencies</li></ul>
  </div>
</section>

<section class="section section--dark">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">Sound familiar?</p>
      <h2>Your leads aren't the problem. <em>What happens next is.</em></h2>
    </div>
    <div class="grid grid--3">
      <article class="card card--dark"><span class="card__num">01</span><h3>Slow replies</h3><p>Leads come in, but nobody answers for hours, so they book with whoever replied first.</p></article>
      <article class="card card--dark"><span class="card__num">02</span><h3>Missed calls</h3><p>Calls go to voicemail while you're working, and straight to your competitor.</p></article>
      <article class="card card--dark"><span class="card__num">03</span><h3>Follow-up in your head</h3><p>Follow-up lives in a notebook or spreadsheet, so warm leads quietly go cold.</p></article>
      <article class="card card--dark"><span class="card__num">04</span><h3>No-shows</h3><p>People book, then forget. Every empty slot is revenue you can't get back.</p></article>
      <article class="card card--dark"><span class="card__num">05</span><h3>Too many tools</h3><p>Forms, calendars, email and payments that don't talk to each other.</p></article>
      <article class="card card--dark"><span class="card__num">06</span><h3>No clear picture</h3><p>You can't see where clients come from, or where they drop off.</p></article>
    </div>
    <p class="section__kicker">Every one of these has a fix. We build it for you.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">What we build</p>
      <h2>One system, from first click <em>to paying client.</em></h2>
    </div>
    <div class="grid grid--3">{service_cards()}</div>
    <div class="center"><a href="/services" class="btn btn--outline">Explore all services</a></div>
  </div>
</section>

{WORKFLOW_DEMO}

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">Selected work</p>
      <h2>Systems we've built <em>for real businesses.</em></h2>
    </div>
    <div class="wk-grid">{work_cards(WORK[1:4])}</div>
    <div class="center"><a href="/work" class="btn btn--outline">See all projects</a></div>
  </div>
</section>

<section class="section section--dark">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">How it works</p>
      <h2>Clear steps. <em>No guesswork.</em></h2>
    </div>
    {PROCESS}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">Reviews</p>
      <h2>Don't take our word for it. <em>Take theirs.</em></h2>
    </div>
    {VIDEO_REVIEWS}
    <div class="reviews">{review_shots(REVIEWS[:4])}</div>
    <div class="center"><a href="/reviews" class="btn btn--outline">Read all reviews</a></div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap split split--founder">
    <img class="founder__photo" src="/assets/img/abiola.webp" alt="Abiola Tiamiyu, founder of Primus CRM Labs" width="880" height="1100" loading="lazy">
    <div class="split__copy">
      <p class="eyebrow">Meet the founder</p>
      <h2>Hi, I'm <em>Abiola.</em></h2>
      <p>I'm a GoHighLevel specialist and automation expert. I've built CRM systems, funnels and automations for coaches, clinics, credit repair firms and home service businesses across the US, UK and Europe.</p>
      <p>I started Primus CRM Labs to give service businesses a system that works as hard as they do.</p>
      <a href="/about" class="btn btn--primary">More about me</a>
    </div>
  </div>
</section>""")

pages["services"] = page("services",
    "Services | Primus CRM Labs",
    "GoHighLevel CRM setup, funnels, workflow automation, AI receptionist, booking and payments, and ongoing system care for service businesses.",
    page_hero("Services", "Everything your leads need, <em>in one system.</em>",
              "We design, build and look after GoHighLevel systems for service businesses. Pick one piece or let us build the whole thing.")
    + '<section class="section"><div class="wrap service-list">'
    + "".join(f"""<article class="service" id="{sid}">
        <div class="service__head">
          <div class="card__icon" aria-hidden="true"><svg viewBox="0 0 24 24">{icon}</svg></div>
          <h2>{name}</h2>
        </div>
        <p class="service__desc">{desc}</p>
        <ul class="checks">{''.join(f'<li>{b}</li>' for b in bullets)}</ul>
      </article>""" for sid, name, icon, desc, bullets in SERVICES)
    + """</div></section>
<section class="section section--dark">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">Works with your tools</p>
      <h2>Connected to the apps <em>you already use.</em></h2>
    </div>
    <ul class="logos"><li>GoHighLevel</li><li>Stripe</li><li>Zapier</li><li>Make</li><li>n8n</li><li>OpenAI</li><li>Google Calendar</li><li>Gmail &amp; Outlook</li><li>Klarna</li><li>RingCentral</li><li>Webflow</li><li>WordPress</li></ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">How it works</p>
      <h2>Clear steps. <em>No guesswork.</em></h2>
    </div>
    """ + PROCESS.replace("steps", "steps steps--light", 1) + """
  </div>
</section>""")

pages["work"] = page("work",
    "Our Work | Primus CRM Labs",
    "GoHighLevel websites, funnels and automation workflows built for real estate, credit repair, coaching, health, home services, agencies and more.",
    page_hero("Our work", "Systems we've built <em>for real businesses.</em>",
              "Websites, funnels and automations live today. Click any project to see the real page.")
    + f"""<section class="section"><div class="wrap">{work_filters()}<div class="wk-grid" id="work-grid">{work_cards(WORK)}</div></div></section>
{WORKFLOW_DEMO}""")

pages["reviews"] = page("reviews",
    "Client Reviews | Primus CRM Labs",
    "Real, unedited 5-star reviews and video testimonials from Primus CRM Labs clients.",
    page_hero("Reviews", "Don't take our word for it. <em>Take theirs.</em>",
              "Real, unedited reviews from clients. Click any review to view it full size.")
    + f"""<section class="section"><div class="wrap">
    {VIDEO_REVIEWS}
    <div class="reviews">{review_shots(REVIEWS)}</div>
  </div></section>""")

pages["pricing"] = page("pricing",
    "Packages | Primus CRM Labs",
    "GoHighLevel packages for service businesses: Lead Capture, Full Client System and monthly System Care. Get a custom quote.",
    page_hero("Packages", "Choose your <em>system.</em>",
              "Every business is different, so every quote is too. Book a call and you'll get a clear plan and price within 24 hours.")
    + f"""<section class="section section--dark"><div class="wrap">{PLANS}</div></section>
<section class="section section--tint">
  <div class="wrap wrap--narrow">
    <div class="section__head">
      <p class="eyebrow">Questions</p>
      <h2>Straight answers <em>before you book.</em></h2>
    </div>
    {faq_block(FAQ)}
  </div>
</section>""")

pages["about"] = page("about",
    "About Abiola | Primus CRM Labs",
    "Meet Abiola Tiamiyu, founder of Primus CRM Labs, a GoHighLevel specialist building CRM and automation systems for service businesses.",
    f"""<section class="section">
  <div class="wrap split split--founder">
    <img class="founder__photo" src="/assets/img/abiola.webp" alt="Abiola Tiamiyu, founder of Primus CRM Labs" width="880" height="1100">
    <div class="split__copy">
      <p class="eyebrow">About</p>
      <h1 class="about__title">Hi, I'm <em>Abiola.</em></h1>
      <p>I'm a GoHighLevel specialist and automation expert, and the founder of Primus CRM Labs. I've built CRM systems, funnels and automations for coaches, clinics, credit repair firms, senior living homes and home service businesses across the US, UK and Europe.</p>
      <p>Again and again, I saw the same problem: businesses spending good money to get leads, then losing them to slow replies, missed calls and follow-up that never happened. So I started Primus CRM Labs to fix exactly that, with systems that capture every enquiry, reply in seconds and keep the calendar full.</p>
      <p>"Primus" means "first". That's the goal for every client: be the first to reply, the first to book, and the first choice in your market.</p>
      {socials("socials socials--dark")}
    </div>
  </div>
</section>
<section class="section section--dark">
  <div class="wrap">
    <div class="section__head">
      <p class="eyebrow">How I work</p>
      <h2>What you can <em>count on.</em></h2>
    </div>
    <div class="grid grid--3">
      <article class="card card--dark"><h3>A clear plan up front</h3><p>Before anything is built, you get the scope, timeline and milestones in writing. No surprises.</p></article>
      <article class="card card--dark"><h3>Everything tested</h3><p>Every form, booking, message and automation is tested end to end before it goes live.</p></article>
      <article class="card card--dark"><h3>You own it all</h3><p>Your account, your contacts, your system. Everything is built in your GoHighLevel account.</p></article>
      <article class="card card--dark"><h3>Plain-English updates</h3><p>Regular progress updates without the jargon, and fast replies when you have a question.</p></article>
      <article class="card card--dark"><h3>Training included</h3><p>You and your team get a walkthrough so you know exactly how your system works.</p></article>
      <article class="card card--dark"><h3>Support after launch</h3><p>We don't disappear after go-live. Ongoing care keeps your system working as you grow.</p></article>
    </div>
  </div>
</section>""")

pages["contact"] = page("contact",
    "Book a Free Strategy Call | Primus CRM Labs",
    "Book a free 30-minute strategy call with Primus CRM Labs, or reach us by email or WhatsApp.",
    page_hero("Contact", "Book your free <em>strategy call.</em>",
              "30 minutes. We'll look at how leads reach you today, show you where they're slipping away, and map out the system that fixes it. No pressure, no obligation.")
    + f"""<section class="section section--dark section--tight">
  <div class="wrap book">
    <div class="book__main">
      <div class="book__calendar">
        <iframe src="https://api.leadconnectorhq.com/widget/booking/{SITE['calendar_id']}" title="Book a free strategy call with Primus CRM Labs" scrolling="no" id="{SITE['calendar_id']}_booking"></iframe>
      </div>
      <div class="book__chat">
        <h2>Prefer to chat first?</h2>
        <p>Send a quick message on WhatsApp or by email and Abiola will get back to you.</p>
        <div class="book__actions">
          <a class="btn btn--whatsapp" href="{SITE['whatsapp']}" target="_blank" rel="noopener">Chat on WhatsApp</a>
          <a class="btn btn--ghost-light" href="mailto:{SITE['email']}?subject=Enquiry%20from%20your%20website">Send an email</a>
        </div>
        <dl class="book__details">
          <div><dt>Email</dt><dd><a href="mailto:{SITE['email']}">{SITE['email']}</a></dd></div>
          <div><dt>WhatsApp</dt><dd><a href="{SITE['whatsapp']}" target="_blank" rel="noopener">{SITE['phone_display']}</a></dd></div>
          <div><dt>Hours</dt><dd>Mon–Sun · 8am–10pm West African Time (WAT)</dd></div>
        </dl>
        {socials("socials")}
      </div>
    </div>
    <aside class="book__alt">
      <h2>Not ready to book?</h2>
      <p>Leave your details and we'll reply within one business day.</p>
      <div id="lead-form" class="book__form"></div>
    </aside>
  </div>
</section>
<section class="section section--tint">
  <div class="wrap wrap--narrow">
    <div class="section__head">
      <p class="eyebrow">Questions</p>
      <h2>Straight answers <em>before you book.</em></h2>
    </div>
    {faq_block(FAQ)}
  </div>
</section>""",
    extra_scripts='<script src="https://link.msgsndr.com/js/form_embed.js" defer></script>\n')

pages["privacy"] = page("privacy", "Privacy Policy | Primus CRM Labs",
    "How Primus CRM Labs collects and uses information from this website.",
    page_hero("Legal", "Privacy <em>policy</em>", "How we handle the details you share with us.")
    + '\n<section class="section"><div class="wrap wrap--narrow legal">\n'
    + open("content/privacy.html", encoding="utf-8").read()
    + '\n</div></section>')


def shot(file, caption, wide=False):
    return f"""<figure class="cs-shot{' cs-shot--wide' if wide else ''}">
      <span class="wk__bar"><i></i><i></i><i></i></span>
      <img src="/assets/work/next-key-mortgage/{file}" alt="{caption}" loading="lazy">
      <figcaption>{caption}</figcaption>
    </figure>"""


pages["work/next-key-mortgage"] = page("work",
    "Next Key Mortgage case study | Primus CRM Labs",
    "How Primus CRM Labs built Next Key Mortgage's loan pages, per-program pre-qualification forms and GoHighLevel application workflows.",
    page_hero("Case study · Mortgage brokerage",
              "Next Key Mortgage: <em>from first click to a complete loan file.</em>",
              "Loan pages, a pre-qualification form for every program and GoHighLevel workflows that route each application, chase missing documents and alert the loan officer.")
    + f"""<section class="section cs">
  <div class="wrap cs__wrap">
    <aside class="cs__facts">
      <dl>
        <div><dt>Client</dt><dd>Next Key Mortgage<br><span>powered by Nexa Lending · Ruston, GA</span></dd></div>
        <div><dt>Industry</dt><dd>Mortgage brokerage</dd></div>
        <div><dt>Built with</dt><dd>GoHighLevel · WordPress · Make · dedicated email domain</dd></div>
        <div><dt>Scope</dt><dd>Website loan pages, pre-qualification forms, application workflows, pipeline and email setup</dd></div>
      </dl>
      <a class="btn btn--primary" href="https://nextkeymortgage.com" target="_blank" rel="noopener">Visit the live site ↗</a>
    </aside>

    <div class="cs__story">
      <h2>The challenge</h2>
      <p>Next Key Mortgage is a broker, not a bank. They shop more than 250 lenders and offer over a dozen loan programs, from FHA and VA to DSCR, fix-and-flip and new construction. Every program needs different details and different documents.</p>
      <p>One generic contact form couldn't capture that. Loan officers were getting enquiries with half the information they needed, then spending their time on back-and-forth emails and chasing paperwork instead of closing loans.</p>

      <h2>What I built</h2>
      <h3>1. Loan pages that lead straight to the right application</h3>
      <p>On their WordPress site, each loan program got its own card with a clear "Apply This Loan" button. The Apply Now page has a loan selector grouped into <em>buying or refinancing</em> and <em>investment property</em>. Pick a program and the matching form loads right there.</p>
      {shot("02-website-loan-cards.webp", "Loan program cards, each with its own Apply button", True)}
      {shot("03-website-apply-selector.webp", "Apply Now: choose a loan program and its form appears", True)}

      <h3>2. A pre-qualification form for every loan program</h3>
      <p>Each program has its own GoHighLevel form that asks only what that loan needs. They take about two minutes and don't ask for an SSN, so more people finish them. Every answer, including loan type, lands on the contact record in the CRM.</p>
      {shot("04-prequal-form-va.webp", "VA loan pre-qualification form in GoHighLevel", True)}

      <h3>3. Application workflows that run the follow-up</h3>
      <p>I built a set of workflows covering the whole application: <strong>Application Started</strong>, <strong>Application Sent follow-up</strong> and <strong>Application Submitted</strong>, plus routing workflows for loans that need special handling, like DSCR and construction.</p>
      {shot("05-workflows-list.webp", "Application workflows in the Next Key Mortgage sub-account", True)}
      <p>When an application is submitted, the workflow:</p>
      <ul class="cs__list">
        <li>sends the application to Make to build a MISMO file for the loan software</li>
        <li>tags the contact and sets their application status to Submitted</li>
        <li>texts and emails the applicant a confirmation, personalised with their name and loan type</li>
        <li>texts the loan officer so nothing waits in an inbox</li>
        <li>creates an opportunity in the pipeline</li>
        <li>checks whether the required documents are in. Complete files are tagged and marked Docs Complete; incomplete ones move to Docs Pending so missing paperwork is followed up automatically</li>
      </ul>
      {shot("06-application-submitted-workflow.webp", "Application Submitted: MISMO file, tags, status, SMS and email", True)}
      {shot("07-docs-branching.webp", "Document check: Docs complete vs Docs missing branches", True)}
      {shot("08-confirmation-email.webp", "The confirmation email, personalised with name and loan type", True)}

      <h3>4. Emails that land in the inbox</h3>
      <p>All system emails send from a dedicated domain, mg.nextkeymortgage.com, instead of a shared one. That protects the brand's sender reputation and keeps confirmations and document requests out of spam.</p>
      {shot("09-dedicated-email-domain.webp", "Dedicated sending domain set up in GoHighLevel email services", True)}

      <h2>The result</h2>
      <p>Applicants now pick their loan, answer a short form made for it and hear back straight away. Loan officers get an alert and a structured file with the right details, already in the pipeline. Missing documents are flagged and chased by the system, not by hand. The team can see where every application stands at a glance.</p>

      <div class="cs__cta">
        <h2>Want this for your business?</h2>
        <p>I build the same kind of system for service businesses: forms that ask the right questions, follow-up that runs itself and a pipeline you can trust.</p>
        <a class="btn btn--primary" href="/contact">Book a free strategy call</a>
        <a class="btn btn--outline" href="/work">See more work</a>
      </div>
    </div>
  </div>
</section>""")

if __name__ == "__main__":
    import os
    for name, html in pages.items():
        os.makedirs(os.path.dirname(name) or ".", exist_ok=True)
        with open(f"{name}.html", "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", name + ".html")
