#!/usr/bin/env python3
"""Builds the Remote Viewfinder site pages from one shared header and footer.

Edit the page bodies below, then run:  python3 tools/build.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://kssp-apps.github.io/remote-viewfinder-site/"
EFFECTIVE = "17 December 2026"
NAV = [("index.html#features", "Features", True), ("index.html#how", "How it works", True),
       ("privacy.html", "Privacy", False), ("terms.html", "Terms", False), ("contact.html", "Contact", False)]


def nav(current):
    out = []
    for h, t, hide in NAV:
        cls = ' class="hide-s"' if hide else ""
        cur = ' aria-current="page"' if h == current else ""
        out.append(f'<a{cls} href="{h}"{cur}>{t}</a>')
    return "".join(out)


def head(name, title, desc):
    url = SITE + ("" if name == "index.html" else name)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b0b0b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Remote Viewfinder">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}store/feature-graphic-1024x500.png">
<meta name="twitter:card" content="summary_large_image">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; base-uri 'self'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<link rel="icon" href="img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="img/icon.png">
<link rel="stylesheet" href="style.css?v=3">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap">
  <a class="brand" href="./"><img src="img/icon.png" alt="" width="34" height="34"><span>Remote Viewfinder</span></a>
  <nav aria-label="Main">{nav(name)}</nav>
</div></header>
<main id="main">
"""


FOOT = """</main>
<footer><div class="wrap">
  <div>&copy; 2026 <a href="https://kssp-apps.github.io/"><b>kssp apps</b></a> &middot; Remote Viewfinder is a kssp apps app</div>
  <div class="links"><a href="./">Home</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="contact.html">Contact</a><a href="https://kssp-apps.github.io/">More apps</a></div>
</div></footer>
</body>
</html>
"""

def ico(path):
    return f'<div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div>'

FEATURES = [
    ('<rect x="3" y="6" width="18" height="13" rx="2"/><circle cx="12" cy="12.5" r="3.5"/><path d="M8 6l1.5-2h5L16 6"/>',
     "Live view on your second phone", "A smooth, low-latency stream from the camera phone, straight to the viewfinder. Tap to focus, pinch or tap to zoom."),
    ('<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
     "Real camera controls", "Photo, video, timer, flash, ratio, zoom steps, Portrait, Night and HDR where the phone supports them, and a full Pro mode."),
    ('<path d="M12 2v6M5 9l2 2M19 9l-2 2M3 15h3M18 15h3"/><rect x="8" y="12" width="8" height="10" rx="2"/>',
     "Volume-key shutter", "Press a volume key on either phone to take the shot, or switch the viewfinder's keys to zoom."),
    ('<path d="M12 3l7 4v5c0 4.5-3 8-7 9-4-1-7-4.5-7-9V7z"/><path d="M9 12l2 2 4-4"/>',
     "Private by design", "No account, no ads, no analytics and no internet permission. Your phones talk directly to each other, encrypted."),
    ('<rect x="2" y="7" width="17" height="10" rx="2"/><path d="M22 11v2M6 10v4M9.5 10v4"/>',
     "Easy on the battery", "The camera sleeps when nobody is using the viewfinder, the screens are released, and the radio goes quiet in the background."),
    ('<path d="M12 3v12M7 10l5 5 5-5"/><path d="M5 21h14"/>',
     "Full quality, where you want it", "Photos and videos are saved on the camera phone. Copy any shot to the viewfinder phone with one tap."),
]

INDEX = f"""<div class="hero wrap">
  <div>
    <div class="kicker">A <a href="https://kssp-apps.github.io/">kssp apps</a> app &middot; Android</div>
    <h1>One phone shoots.<br><span>The other one sees.</span></h1>
    <p class="lead">Remote Viewfinder turns a second Android phone into a wireless viewfinder and remote for your main camera phone. Put the good camera on a tripod, frame and shoot from anywhere in the room.</p>
    <div class="btns"><a class="btn primary" href="#get">Get Remote Viewfinder</a><a class="btn" href="#how">How it works</a></div>
  </div>
  <div class="phones" aria-hidden="true">
    <div class="glow"></div>
    <div class="phone a"><img src="img/camera.jpg" alt="" width="508" height="1100"></div>
    <div class="phone b"><img src="img/viewfinder.jpg" alt="" width="540" height="853"></div>
  </div>
</div>

<section id="features"><div class="wrap">
  <h2>Your camera, <span>within reach</span>.</h2>
  <p class="sub">Group photos you are actually in. Low angles without lying on the floor. Wildlife and time-lapse setups you don't have to stand next to.</p>
  <div class="grid">
    {"".join(f'<div class="card">{ico(p)}<h3>{t}</h3><p>{d}</p></div>' for p, t, d in FEATURES)}
  </div>
</div></section>

<section><div class="wrap">
  <h2>A closer look</h2>
  <p class="sub">The viewfinder phone shows the live view and every control. The camera phone just shoots, and can go dark to save power.</p>
  <div class="shots">
    <figure><img src="img/viewfinder.jpg" alt="Viewfinder phone showing the live view, zoom steps and shutter" loading="lazy" width="540" height="853"><figcaption>Live view and zoom</figcaption></figure>
    <figure><img src="img/pro.jpg" alt="Pro mode with ISO, shutter speed, EV, focus and white balance" loading="lazy" width="540" height="853"><figcaption>Pro mode</figcaption></figure>
    <figure><img src="img/quick.jpg" alt="Quick settings: timer, grid, torch, volume keys, live view, auto sleep, copy here" loading="lazy" width="540" height="853"><figcaption>Quick settings</figcaption></figure>
    <figure><img src="img/sleep.jpg" alt="Camera asleep screen with a Tap to wake button" loading="lazy" width="540" height="853"><figcaption>Auto sleep</figcaption></figure>
  </div>
</div></section>

<section id="how"><div class="wrap">
  <h2>Set up in a minute</h2>
  <p class="sub">Install the app on both phones. No account, no Wi-Fi network and no cables needed.</p>
  <div class="steps">
    <div class="card"><h3>Pick the camera</h3><p>On the phone with the best camera, open the app and choose <b>Camera</b>. Mount it where you want the shot.</p></div>
    <div class="card"><h3>Pick the viewfinder</h3><p>On the other phone, choose <b>Viewfinder</b>. The phones find each other over Bluetooth and Wi-Fi Direct.</p></div>
    <div class="card"><h3>Pair once</h3><p>The first time, both phones show the same 4-digit code. Tap <b>Pair</b> on both. After that they reconnect on their own.</p></div>
    <div class="card"><h3>Shoot</h3><p>Frame, zoom and press the shutter or a volume key. Photos and videos land in the camera phone's gallery.</p></div>
  </div>
</div></section>

<section class="faq"><div class="wrap">
  <h2>Questions</h2>
  <p class="sub"></p>
  <details><summary>Which phones does it work with?</summary><p>Two Android phones running Android 10 or later with Google Play services. It was built and tuned with a Galaxy S25 Ultra as the camera and a Galaxy Z Fold as the viewfinder, and the roles can be swapped at any time.</p></details>
  <details><summary>Does it need the internet or a Wi-Fi network?</summary><p>No. The phones connect directly using Google Nearby Connections (Bluetooth, then Wi-Fi Direct for the video). The app does not have internet permission.</p></details>
  <details><summary>Where are my photos saved?</summary><p>On the camera phone, in its gallery, at full quality. Tap the thumbnail on the viewfinder and choose <b>Save to this phone</b> to copy one across, or turn on <b>Copy here</b> in quick settings to copy every shot.</p></details>
  <details><summary>How far apart can the phones be?</summary><p>Usually anywhere in the same room or a little beyond. Walls and interference reduce the range. Choosing the <b>Saver</b> live view helps on a weak link.</p></details>
  <details><summary>Why does it ask for location and nearby devices?</summary><p>Android requires these permissions for apps that search for nearby phones over Bluetooth and Wi-Fi. Remote Viewfinder never reads or stores your location. See the <a href="privacy.html">privacy policy</a>.</p></details>
  <details><summary>Will it drain my battery?</summary><p>The camera switches itself off after a few minutes without use (1 to 10 minutes, your choice), the camera phone's screen goes dark while it streams, and both phones go quiet when the app is in the background.</p></details>
</div></section>

<section id="get" class="cta"><div class="wrap">
  <div class="card">
    <h2>Coming to <span>Google Play</span></h2>
    <p class="sub" style="margin:14px auto 0">Remote Viewfinder is in closed testing. Want to try it early? <a href="contact.html">Get in touch</a>.</p>
  </div>
</div></section>
"""

PRIVACY = f"""<div class="doc">
<h1>Privacy Policy</h1>
<p class="eff">Effective {EFFECTIVE}</p>
<p class="note">In short: Remote Viewfinder does not collect, sell or share any personal data. It has no accounts, ads, analytics or crash reporting, and it does not have internet permission. Your two phones talk directly to each other, and your photos stay on your phones.</p>

<p>This policy explains how the Remote Viewfinder Android app (&ldquo;the app&rdquo;), made by kssp apps (&ldquo;the developer&rdquo;, &ldquo;we&rdquo;), handles information.</p>

<h2>Information we collect</h2>
<p>None. The developer runs no servers for this app and receives nothing from it: no photos, videos, device identifiers, usage data or location.</p>

<h2>What goes between your two phones</h2>
<ul>
  <li><b>Live view and controls.</b> The camera phone streams its live view, and the viewfinder phone sends commands such as zoom, focus and shutter. This travels directly between the two phones using Google Nearby Connections over Bluetooth and Wi-Fi Direct, encrypted end to end. It does not go to the developer or to the internet, and the live stream is not recorded.</li>
  <li><b>Photo and video copies.</b> After a shot, the camera phone sends a small preview to the viewfinder. A full-quality copy is sent only if you turn on <b>Copy here</b> or tap <b>Save to this phone</b>.</li>
  <li><b>Device name.</b> Each phone shows the other's name (for example &ldquo;Galaxy Z Fold8&rdquo;). While it is waiting for a viewfinder, the camera phone advertises this name so the other phone can find it, so other phones nearby that run Remote Viewfinder could see it.</li>
  <li><b>Pairing.</b> The first time two phones connect, you confirm a matching 4-digit code on both. The camera phone then creates a random key and sends it to the viewfinder over the encrypted link. Both phones use it to recognise each other later. Phones that are not paired receive no video, files or control.</li>
</ul>

<h2>What is stored on your phones</h2>
<ul>
  <li><b>Photos and videos</b> you take are saved in the camera phone's gallery. Copies you choose to save go to the viewfinder phone's gallery, in a &ldquo;RemoteViewfinder&rdquo; folder. They stay there until you delete them.</li>
  <li><b>App settings</b> (the role you picked, auto-sleep time and similar) and the <b>pairing key</b> are kept in the app's private storage. They are excluded from cloud backups and are deleted when you clear the app's data or uninstall it.</li>
</ul>

<h2>Permissions and why they are needed</h2>
<ul>
  <li><b>Camera:</b> to show the live view and take photos and videos on the camera phone.</li>
  <li><b>Microphone:</b> to record sound in videos. It is used only while a video is recording, and the sound is saved only into that video file. If you deny it, videos are recorded without sound.</li>
  <li><b>Nearby devices</b> (Bluetooth and Nearby Wi-Fi): to find and connect to your other phone.</li>
  <li><b>Location:</b> Android requires it for apps that scan for nearby Bluetooth and Wi-Fi devices. The app never reads, stores or sends your location.</li>
  <li><b>Wi-Fi state and wake lock:</b> to set up the direct Wi-Fi link and keep it running while you shoot.</li>
</ul>

<h2>Google Play services</h2>
<p>The connection between the phones is provided by Google Play services (Nearby Connections), which is part of Android on your phone. Google's handling of data in Play services is covered by the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>. If you install the app from Google Play, Google Play may also provide the developer with aggregated statistics such as install counts and crash rates, which do not identify you.</p>

<h2>Sharing and selling</h2>
<p>The developer does not share or sell any information, because it does not have any.</p>

<h2>Children</h2>
<p>The app is not directed at children under 13, and the developer does not knowingly collect information from anyone.</p>

<h2>Security</h2>
<p>The link between the phones is encrypted by Nearby Connections. On top of that, the app only trusts a phone that has been paired with you, checks each reconnection with the pairing key, and only accepts incoming files that are real photos or videos.</p>

<h2>Your choices</h2>
<p>You can deny or revoke any permission in Android settings. You can delete photos and videos from your gallery at any time. Clearing the app's data or uninstalling it removes its settings and pairing key.</p>

<h2>Changes</h2>
<p>If this policy changes, the new version will be posted at <a href="{SITE}privacy.html">{SITE}privacy.html</a> with a new effective date.</p>

<h2>Contact</h2>
<p>Questions or privacy requests: use the <a href="contact.html">contact form</a>.</p>
</div>
"""

TERMS = f"""<div class="doc">
<h1>Terms of Use</h1>
<p class="eff">Effective {EFFECTIVE}</p>
<p>Remote Viewfinder (&ldquo;the app&rdquo;) is made by kssp apps (&ldquo;the developer&rdquo;). By downloading or using the app you agree to these terms. If you do not agree, please do not use the app.</p>

<h2>Use of the app</h2>
<p>The app lets one of your phones control and see through the camera of another. Use it only with phones you own or are allowed to use.</p>

<h2>Respect other people</h2>
<p>You are responsible for what you photograph and record. Follow the law where you are, including laws on privacy, consent and recording. Do not use the app to photograph or record people secretly or where they can expect privacy, and do not leave a camera phone running somewhere it should not be.</p>

<h2>Your equipment</h2>
<p>A phone left on a tripod, ledge or mount can fall, overheat or be taken. Take care where you place it. The app shows the camera phone's battery and temperature to help, but you are responsible for your devices.</p>

<h2>License</h2>
<p>You get a personal, non-exclusive, non-transferable license to use the app on devices you own or control. You may not copy, modify, reverse engineer, redistribute or resell the app except where the law allows it.</p>

<h2>Compatibility</h2>
<p>The app relies on Android's camera features and on Google Play services (Nearby Connections). Features such as Portrait, Night or HDR, the range of the connection and the image quality depend on your phones, and may change when those platforms change.</p>

<h2>No warranty</h2>
<p>The app is provided &ldquo;as is&rdquo; and &ldquo;as available&rdquo;, without warranties of any kind, express or implied, including fitness for a particular purpose. The developer does not guarantee that it will be error-free, that every shot will be captured, or that it will always be available.</p>

<h2>Limitation of liability</h2>
<p>To the fullest extent permitted by law, the developer is not liable for any indirect, incidental or consequential damages arising from your use of the app, including missed or lost photos and videos, or damage to devices.</p>

<h2>Trademarks</h2>
<p>Android, Google Play and Google Play services are trademarks of Google LLC. Samsung, Galaxy, Galaxy S25 Ultra and Galaxy Z Fold are trademarks of Samsung Electronics Co., Ltd. Bluetooth and Wi-Fi Direct are trademarks of their respective owners. Remote Viewfinder is an independent app and is not affiliated with or endorsed by them.</p>

<h2>Privacy</h2>
<p>How the app handles data is described in the <a href="privacy.html">Privacy Policy</a>.</p>

<h2>Changes</h2>
<p>The developer may update these terms. The current version is at <a href="{SITE}terms.html">{SITE}terms.html</a>. Continued use of the app after an update means you accept the new terms.</p>

<h2>Contact</h2>
<p>Questions about these terms: use the <a href="contact.html">contact form</a>.</p>
</div>
"""

CONTACT = """<div class="doc">
<h1>Contact</h1>
<p class="eff">Questions, bug reports, privacy requests or ideas for Remote Viewfinder.</p>
<p>Fill in the form and press <b>Send</b>. It opens your own email app with the message ready, addressed to the developer. Nothing is sent until you send that email yourself, and nothing you type here is stored on this website.</p>
<form id="cf" novalidate>
  <label>Your name (optional)<input id="cf-name" autocomplete="name"></label>
  <label>Your email (so the developer can reply)<input id="cf-email" type="email" autocomplete="email" required></label>
  <label>Topic<select id="cf-topic"><option>Question</option><option>Bug report</option><option>Closed testing</option><option>Privacy request</option><option>Feature suggestion</option><option>Other</option></select></label>
  <label>Message<textarea id="cf-msg" required></textarea></label>
  <label class="hp" aria-hidden="true">Leave this empty<input id="cf-hp" tabindex="-1" autocomplete="off"></label>
  <p style="margin:0;color:var(--lo);font-size:14px">For bugs, please include both phone models, their Android versions, and which phone was the camera.</p>
  <button class="btn primary" type="submit">Send</button>
</form>
<p id="cf-err" role="alert" style="color:#ff8a80"></p>
<noscript><p>JavaScript is needed to open your email app from this form. You can also write from your own email app to kssp.apps [at] gmail.com.</p></noscript>
<p style="margin-top:28px">See also the <a href="privacy.html">privacy policy</a> and the <a href="terms.html">terms of use</a>.</p>
</div>
<script src="contact.js"></script>
"""

NOTFOUND = """<div class="doc"><h1>Page not found</h1><p class="eff">That page doesn't exist.</p><p><a class="btn primary" href="./">Back to Remote Viewfinder</a></p></div>
"""

PAGES = {
    "index.html": ("Remote Viewfinder — use a second phone as your camera's viewfinder",
                   "Remote Viewfinder turns a second Android phone into a wireless viewfinder and remote for your camera phone: live view, Pro controls, volume-key shutter. Private and offline.", INDEX),
    "privacy.html": ("Privacy Policy — Remote Viewfinder", "Remote Viewfinder collects no personal data: no accounts, ads, analytics or internet access.", PRIVACY),
    "terms.html": ("Terms of Use — Remote Viewfinder", "Terms of use for the Remote Viewfinder Android app by kssp apps.", TERMS),
    "contact.html": ("Contact — Remote Viewfinder", "Contact the developer of Remote Viewfinder.", CONTACT),
    "404.html": ("Not found — Remote Viewfinder", "Page not found.", NOTFOUND),
}

for name, (title, desc, body) in PAGES.items():
    (ROOT / name).write_text(head(name, title, desc) + body + FOOT)
print("built", ", ".join(PAGES))
