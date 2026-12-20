"""Draws the header, about panel, project cards and tech stack. Edit the text below, then run: python scripts/build.py"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
BG, PANEL, LINE, TEXT, MUTED = "#0f1114", "#14171b", "#232930", "#e8ecf1", "#8e98a6"
BLUE, MINT, VIOLET, AMBER, ROSE = "#4c8dff", "#7ee0c3", "#9b82ff", "#ffd37a", "#ff8f9b"
FONT = "Segoe UI,-apple-system,Helvetica,Arial,sans-serif"
MONO = "Cascadia Code,Consolas,SFMono-Regular,monospace"
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def text(x, y, value, size=14, colour=TEXT, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{colour}" font-weight="{weight}" {extra}>{escape(value)}</text>'


def save(name, width, height, label, body, style=""):
    gradient = f'<defs><linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient></defs>'
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'font-family="{FONT}" role="img" aria-label="{escape(label)}"><style>{style}{CALM}</style>{gradient}{body}</svg>\n',
        encoding="utf-8")


def panel(width, height):
    return f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="16" fill="{PANEL}" stroke="{LINE}"/>'


def header():
    roles = ["AI and Robotics Engineer", "Embedded Systems Builder", "Founder of Skyforix"]
    style = (".r{opacity:0;animation:role 12s infinite}"
             "@keyframes role{0%{opacity:0;transform:translateY(8px)}4%,29%{opacity:1;transform:none}33%,100%{opacity:0}}"
             ".p{stroke-dasharray:28 600;animation:run 4s linear infinite}@keyframes run{from{stroke-dashoffset:628}to{stroke-dashoffset:0}}"
             ".n{animation:blink 2.4s ease-in-out infinite}@keyframes blink{50%{opacity:.25}}")
    body = (f'<rect width="900" height="300" rx="18" fill="{BG}"/>'
            f'<radialGradient id="h"><stop stop-color="{BLUE}" stop-opacity=".28"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>'
            f'<ellipse cx="730" cy="150" rx="260" ry="190" fill="url(#h)"/>')
    # circuit traces running into a chip, with pulses of light travelling along them
    traces = ["M420 40H560L610 90H672", "M470 270H590L640 220V212H672", "M900 60H860L830 90H788", "M900 250H850L812 212H788",
              "M520 150H672", "M700 0V72", "M760 300V232", "M900 150H788", "M760 0V40L730 70V72", "M620 300V270L700 232"]
    for i, d in enumerate(traces):
        body += f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="2"/>'
        body += f'<path class="p" d="{d}" fill="none" stroke="{MINT if i % 3 == 0 else BLUE}" stroke-width="2.5" stroke-linecap="round" style="animation-delay:-{i * 0.7:.1f}s"/>'
        x, y = d[1:].split("H")[0].split("V")[0].split()
        body += f'<circle class="n" cx="{x}" cy="{y}" r="4" fill="{VIOLET}" style="animation-delay:-{i * .3:.1f}s"/>'
    for i in range(5):
        offset = 88 + i * 22
        body += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3a4554"/>'
                        for x, y, w, h in ((584 + offset, 64, 8, 10), (584 + offset, 230, 8, 10), (662, offset - 2 + 6, 10, 8), (788, offset - 2 + 6, 10, 8)))
    body += (f'<rect x="672" y="72" width="116" height="160" rx="16" fill="{PANEL}" stroke="url(#g)" stroke-width="2"/>'
             f'<path d="M738 104 L708 160 H728 L718 204 L754 140 H732 Z" fill="url(#g)"/>')
    body += text(46, 70, "Hello, I am", 17, MUTED) + text(44, 130, "Abu Bakkar", 62, "#ffffff", 700)
    for i, role in enumerate(roles):
        body += text(46, 170, role, 23, MINT, 600, f'class="r" style="animation-delay:{i * 4}s"')
    x = 46
    for chip, width in (("Edge AI", 82), ("Robot vision", 116), ("SLAM", 68), ("RTOS firmware", 128)):
        body += f'<rect x="{x}" y="212" width="{width}" height="32" rx="16" fill="{PANEL}" stroke="{LINE}"/>'
        body += text(x + width / 2, 233, chip, 13, TEXT, 400, 'text-anchor="middle"')
        x += width + 10
    save("header.svg", 900, 300, "Abu Bakkar, AI and robotics engineer", body, style)


def about():
    lines = [("whoami", "AI, robotics and embedded systems engineer"), ("cat work.txt", "Founder of Skyforix  |  Operations Head, BeAlert Fire & Safety"),
             ("ls building/", "rovers/  drones/  companion-bots/  desktop-themes/"), ("echo $FOCUS", "Machines that see, decide and move on their own")]
    style = (".l{animation:show .5s ease-out backwards}@keyframes show{from{opacity:0;transform:translateX(-8px)}}"
             ".c{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}")
    body = panel(900, 260) + f'<path d="M1 40H899" stroke="{LINE}"/>'
    body += "".join(f'<circle cx="{22 + i * 18}" cy="20" r="5.5" fill="{c}"/>' for i, c in enumerate((ROSE, AMBER, MINT)))
    body += text(86, 25, "abu@skyforix: ~", 12, MUTED, 400, f'font-family="{MONO}"')
    for i, (command, output) in enumerate(lines):
        y, delay = 70 + i * 46, i * 0.9
        body += (f'<g class="l" style="animation-delay:{delay}s">' + text(24, y, "$", 14, BLUE, 700, f'font-family="{MONO}"')
                 + text(42, y, command, 14, TEXT, 400, f'font-family="{MONO}"') + text(42, y + 20, output, 14, MINT, 400, f'font-family="{MONO}"') + "</g>")
    body += f'<rect class="c" x="24" y="240" width="9" height="3" fill="{BLUE}"/>'
    save("about.svg", 900, 260, "About: " + " ".join(o for _, o in lines), body, style)


def title(name, label, note):
    body = (f'<rect x="0" y="12" width="5" height="26" rx="2.5" fill="url(#g)"/>' + text(18, 33, label, 22, BLUE, 700)
            + text(882, 32, note, 13, MUTED, 400, 'text-anchor="end"') + f'<path d="M0 49H900" stroke="{MUTED}" stroke-opacity=".25"/>')
    save(f"title-{name}.svg", 900, 52, label, body)


# Small animated drawings, each inside a 120 x 120 box.
def art(kind, colour):
    s = f'fill="none" stroke="{colour}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "hand":
        return (f'<path {s} d="M42 92V52a6 6 0 0 1 12 0v18V34a6 6 0 0 1 12 0v36V40a6 6 0 0 1 12 0v32V50a6 6 0 0 1 12 0v32c0 16-10 26-25 26s-22-8-30-24l-8-14a6 6 0 0 1 10-6z"/>'
                f'<circle class="pulse" cx="60" cy="30" r="14" {s}/>')
    if kind == "pip":
        return (f'<g class="hover"><path {s} d="M60 34V22"/><circle class="pulse" cx="60" cy="17" r="6" fill="{colour}"/>'
                f'<rect x="28" y="34" width="64" height="48" rx="18" {s}/><g class="blink" style="transform-origin:60px 58px">'
                f'<rect x="44" y="51" width="8" height="14" rx="4" fill="{colour}"/><rect x="68" y="51" width="8" height="14" rx="4" fill="{colour}"/></g>'
                f'<rect x="44" y="84" width="32" height="10" rx="5" {s}/><path {s} d="M50 96V108M70 96V108"/></g>')
    if kind == "eyes":
        return "".join(f'<circle cx="{x}" cy="60" r="26" {s}/><g class="look"><circle cx="{x}" cy="60" r="11" fill="{colour}"/><circle cx="{x + 4}" cy="56" r="3" fill="#fff"/></g>' for x in (32, 90))
    if kind == "browser":
        return (f'<rect x="10" y="24" width="100" height="76" rx="10" {s}/><path {s} d="M10 46H110"/><path class="glow" d="M22 33H52" stroke="url(#g)" stroke-width="5" stroke-linecap="round"/>'
                + "".join(f'<rect class="pulse" x="{24 + i * 27}" y="62" width="20" height="20" rx="5" fill="{colour}" style="animation-delay:{i * .4}s"/>' for i in range(3)))
    if kind == "code":
        return (f'<path {s} d="M38 36L14 60L38 84M82 36L106 60L82 84"/><path class="glow" {s} d="M70 28L50 92"/>')
    if kind == "rover":
        return (f'<path {s} d="M24 72H96L88 48H40zM60 48V30M50 30H70"/><circle class="pulse" cx="60" cy="18" r="5" fill="{colour}"/>'
                + "".join(f'<g class="turn" style="transform-origin:{x}px 90px"><circle cx="{x}" cy="90" r="13" {s}/><path {s} d="M{x} 79V101"/></g>' for x in (30, 60, 90)))
    if kind == "bot":
        return (f'<rect x="22" y="36" width="76" height="60" rx="16" {s}/><path {s} d="M60 36V20M22 62H12M98 62H108"/><circle class="pulse" cx="60" cy="16" r="6" fill="{colour}"/>'
                f'<g class="blink" style="transform-origin:60px 60px"><circle cx="44" cy="60" r="7" fill="{colour}"/><circle cx="76" cy="60" r="7" fill="{colour}"/></g><path {s} d="M44 80Q60 90 76 80"/>')
    if kind == "drone":
        return (f'<g class="hover"><rect x="46" y="54" width="28" height="18" rx="6" {s}/><path {s} d="M46 58L26 44M74 58L94 44M46 70L30 84M74 70L90 84"/>'
                + "".join(f'<ellipse class="rotor" cx="{x}" cy="{y}" rx="18" ry="4" fill="{colour}" style="transform-origin:{x}px {y}px"/>' for x, y in ((26, 42), (94, 42), (30, 84), (90, 84))) + "</g>")
    return (f'<rect x="24" y="30" width="72" height="52" rx="10" {s}/><path {s} d="M60 82V96M38 100H82"/>'
            f'<g class="blink" style="transform-origin:60px 56px"><path {s} d="M40 54q7-9 14 0M66 54q7-9 14 0"/></g><path {s} d="M50 68q10 7 20 0"/>')


ART_STYLE = (".pulse{animation:pu 1.8s ease-in-out infinite}@keyframes pu{50%{opacity:.2}}"
             ".glow{animation:pu 2.6s ease-in-out infinite}"
             ".look{animation:lk 5s ease-in-out infinite}@keyframes lk{0%,15%{transform:translate(0)}25%,40%{transform:translate(9px,-3px)}55%,70%{transform:translate(-9px,4px)}85%{transform:translate(0)}}"
             ".blink{animation:bl 4s infinite}@keyframes bl{0%,92%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}"
             ".turn{animation:tu 3s linear infinite}@keyframes tu{to{transform:rotate(360deg)}}"
             ".rotor{animation:ro .25s linear infinite}@keyframes ro{50%{transform:scaleX(.25)}}"
             ".hover{animation:hv 2.6s ease-in-out infinite}@keyframes hv{50%{transform:translateY(-7px)}}")


def card(name, kind, heading, tag, lines, tools, accent):
    body = (panel(440, 210) + f'<rect x="24" y="0" width="60" height="3" rx="1.5" fill="{accent}"/>'
            f'<circle cx="362" cy="88" r="62" fill="{accent}" fill-opacity=".07"/><g transform="translate(302 28)">{art(kind, accent)}</g>'
            + text(24, 44, tag, 11, accent, 700, 'letter-spacing="1.5"') + text(24, 76, heading, 22, "#ffffff", 700)
            + "".join(text(24, 108 + i * 21, line, 14, "#c9d4e0") for i, line in enumerate(lines))
            + f'<path d="M24 170H416" stroke="{LINE}"/>' + text(24, 192, tools, 12, MUTED))
    if tag == "OPEN SOURCE":
        body += text(416, 192, "View code →", 12, accent, 700, 'text-anchor="end"')
    save(f"{name}.svg", 440, 210, f"{heading}: {' '.join(lines)}", body, ART_STYLE)


CARDS = [
    ("gesturedesk", "hand", "GestureDesk", "OPEN SOURCE", ["Control a Windows PC with", "hand gestures on a webcam"], "Python · MediaPipe · OpenCV", BLUE),
    ("robot-eyes", "eyes", "Robot Eyes", "OPEN SOURCE", ["Face-tracking animatronic", "eyes that follow you"], "Raspberry Pi 4 · Python", MINT),
    ("browser-theme", "browser", "Graphite Browser", "OPEN SOURCE", ["Neon tabs and a new tab page", "for Edge and Chrome"], "CSS · JavaScript", VIOLET),
    ("ide-theme", "code", "Graphite IDE", "OPEN SOURCE", ["A calm dark theme for", "Antigravity IDE and VS Code"], "Python · JSON", AMBER),
    ("desktop-pet", "pip", "Pip Desktop Pet", "OPEN SOURCE", ["A robot on your taskbar that", "keeps your reminders"], "Python · PySide6", MINT),
    ("lunar-rover", "rover", "Lunar Rover", "ISRO IRoC-U 2024", ["Autonomous navigation", "and crater evasion"], "ROS · Jetson Nano · LiDAR", MINT),
    ("jarvis", "bot", "Jarvis AI", "KSCST · COLLEGE TOP PROJECT", ["Voice companion with touch-", "based emotion detection"], "Raspberry Pi · Arduino", VIOLET),
    ("drone", "drone", "Hybrid Drone", "KSCST QUALIFIER", ["Solar-assisted UAV for", "disaster relief"], "Arduino C · Python · Naza M Lite", BLUE),
    ("desk-bot", "desk", "AI Desk Bot", "DESK COMPANION", ["OLED expressions and", "touch feedback"], "ESP32", ROSE),
]

STACK = [
    ("Languages", BLUE, ["Python", "C++", "Embedded C", "Bash"]),
    ("AI and vision", VIOLET, ["OpenCV", "TensorFlow", "PyTorch", "scikit-learn", "YOLO"]),
    ("Robotics", MINT, ["ROS Noetic", "ROS 2", "Gazebo", "ArduPilot"]),
    ("Hardware", AMBER, ["Arduino", "Raspberry Pi", "Jetson", "ESP32", "STM32"]),
    ("IoT and tools", ROSE, ["MQTT", "WebSockets", "BLE", "Ubuntu", "Docker", "Git", "Figma"]),
    ("Certifications", "#6fd3e8", ["AI-103", "AI-300", "Cisco CCNA", "CEH", "CompTIA A+", "CompTIA Network+", "AutoCAD"]),
]


CERTS = [
    ("cert-ai103", "AI-103", ["Azure AI Apps and Agents", "Developer Associate"], "Earned 21 Nov 2026  ·  Valid until 22 Nov 2027", BLUE),
    ("cert-ai300", "AI-300", ["Machine Learning Operations", "Engineer Associate"], "Earned 12 Dec 2026  ·  Valid until 13 Dec 2027", VIOLET),
]


def cert(name, code, lines, dates, accent):
    style = ".shine{animation:sh 3.2s ease-in-out infinite}@keyframes sh{50%{opacity:.25}}"
    body = panel(440, 170) + f'<rect x="24" y="0" width="60" height="3" rx="1.5" fill="{accent}"/>'
    # a plain medal with two stars for "Associate"
    body += (f'<path d="M66 34L104 50V90Q104 122 66 138Q28 122 28 90V50Z" fill="{accent}" fill-opacity=".12" stroke="{accent}" stroke-width="2.5"/>'
             + text(66, 82, code, 16, "#ffffff", 700, 'text-anchor="middle"'))
    for i, x in enumerate((54, 78)):
        body += f'<path class="shine" style="animation-delay:{i * .5}s" d="M{x} 96l2.6 6 6.4.6-4.9 4.2 1.5 6.3-5.6-3.4-5.6 3.4 1.5-6.3-4.9-4.2 6.4-.6z" fill="{accent}"/>'
    body += text(128, 42, "MICROSOFT CERTIFIED", 11, accent, 700, 'letter-spacing="1.5"')
    body += "".join(text(128, 72 + i * 24, line, 18, "#ffffff", 700) for i, line in enumerate(lines))
    body += text(128, 136, dates, 12, MUTED)
    save(f"{name}.svg", 440, 170, f"Microsoft Certified: {' '.join(lines)} ({code}). {dates}", body, style)


def stack():
    height = 36 + len(STACK) * 48
    body = panel(900, height)
    for row, (group, colour, items) in enumerate(STACK):
        y, x = 28 + row * 48, 196
        body += f'<circle cx="30" cy="{y + 15}" r="5" fill="{colour}"/>' + text(46, y + 20, group, 14, TEXT, 600)
        for item in items:
            width = round(len(item) * 7.4) + 28
            body += f'<rect x="{x}" y="{y}" width="{width}" height="31" rx="9" fill="{colour}" fill-opacity=".10" stroke="{colour}" stroke-opacity=".4"/>'
            body += text(x + width / 2, y + 20, item, 13, TEXT, 400, 'text-anchor="middle"')
            x += width + 9
    save("stack.svg", 900, height, "Tech stack and certifications", body)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    header()
    about()
    title("projects", "Projects on GitHub", "click a card to open the code")
    title("builds", "Robotics and hardware", "competition and personal builds")
    title("certs", "Microsoft certifications", "earned in 2026")
    for item in CERTS:
        cert(*item)
    title("stack", "Toolbox", "languages, hardware and certifications")
    title("stats", "Live stats", "refreshed daily")
    for item in CARDS:
        card(*item)
    stack()
