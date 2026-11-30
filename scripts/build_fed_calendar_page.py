"""Build /tools/2027-federal-pay-calendar (printable PDF/PNG download page).
Run from repo root after build_fed_calendar_print.py + render_fed_calendar.js:
PYTHONPATH=scripts python3 scripts/build_fed_calendar_page.py"""
from fed_dates import periods, D
from tax_common import page

P26, P27 = periods(2026), periods(2027)
rows = ''.join(f'<tr><td>{d.strftime("%a")}, {d.strftime("%b")} {d.day}</td><td>PP {n} ({"2026" if i < 2 else "2027"} leave year)</td></tr>'
               for i, (n, s, e, d, o) in enumerate([p for p in P26 if p[3].year == 2027] + [p for p in P27 if p[3].year == 2027]))
SITE = 'https://www.toolpinch.com'
embed = (f'<a href="{SITE}/tools/2027-federal-pay-calendar"><img src="{SITE}/assets/2027-federal-pay-calendar-preview.webp" '
         'alt="2027 federal pay calendar with NFC paydays and holidays" width="1056" height="816" style="max-width:100%;height:auto"></a>'
         f'<br><small>2027 federal pay calendar from <a href="{SITE}/tools/federal-pay-periods-2027">ToolPinch</a></small>')
esc = embed.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

calc = f"""<div class="mc-calculator"><h2>Download the 2027 calendar</h2>
<a class="tp-wide" href="/downloads/2027-federal-pay-calendar.pdf" target="_blank" rel="noopener"><img src="/assets/2027-federal-pay-calendar-preview.webp" alt="Preview of the printable 2027 federal pay calendar" width="1056" height="816" style="width:100%;height:auto;border:1px solid rgba(0,0,0,.15);border-radius:6px"></a>
<div class="tp-actions"><a class="mc-button" style="text-align:center;text-decoration:none" href="/downloads/2027-federal-pay-calendar.pdf" download>Download PDF (print-ready)</a>
<a class="tp-btn" style="text-decoration:none" href="/assets/2027-federal-pay-calendar.png" download>Download image (PNG)</a>
<button type="button" class="tp-btn" id="fcShare">Copy link to share</button></div>
<p class="tp-note tp-wide" id="fcMsg">One page, US Letter landscape. Free to print, share and post.</p></div>"""

script = """<script>(()=>{document.addEventListener('DOMContentLoaded',()=>{const b=document.getElementById('fcShare'),m=document.getElementById('fcMsg');
b.addEventListener('click',async()=>{const u=location.origin+location.pathname;try{if(navigator.share){await navigator.share({title:'2027 Federal Pay Calendar',url:u});return}await navigator.clipboard.writeText(u);m.textContent='Link copied: '+u}catch(e){m.textContent=u}});
const c=document.getElementById('fcEmbedCopy');if(c)c.addEventListener('click',async()=>{const t=document.getElementById('fcEmbed');t.select();try{await navigator.clipboard.writeText(t.value);c.textContent='Copied'}catch(e){document.execCommand('copy');c.textContent='Copied'}})})})();</script>"""

body = f"""
<header><p class="mc-kicker mc-dark">What's on it</p><h2>A one-page 2027 federal pay calendar</h2>
<p class="tp-answer">All 12 months of 2027 on one printable page, with <strong>every NFC payday highlighted</strong>, the <strong>11 federal holidays</strong> (plus December 31 for New Year's Day 2028), the pay period number for each two-week period, and the <strong>use-or-lose leave deadline</strong> of November 27, 2027.</p>
<p>Pay period 1 of leave year 2027 runs January 10 to 23 and is paid on Monday, February 1. Four paydays move to a Tuesday because of Monday holidays: January 19, February 16, July 6 and October 12.</p></header>

<section><h2>All 26 NFC paydays in 2027</h2>
<div class="tp-scroll"><table class="tp-table"><thead><tr><th>NFC deposit date</th><th>Pay period</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>Need the start and end date of each pay period or a leave calculator? See the full <a href="/tools/federal-pay-periods-2027">NFC pay period calendar 2027</a>, or check <a href="/tools/what-pay-period-is-it">what pay period it is today</a>.</p></section>

<section><h2>Share or post this calendar</h2>
<p>Unions, agency intranets, newsletters and federal employee groups are welcome to share the calendar. Copy this code to show the image with a link back to the source:</p>
<textarea id="fcEmbed" class="tp-filter" style="max-width:100%;width:100%;height:110px;font-family:ui-monospace,Menlo,monospace;font-size:12px" readonly>{esc}</textarea>
<div class="tp-actions"><button type="button" class="tp-btn" id="fcEmbedCopy">Copy embed code</button></div>
<p class="tp-note">This calendar is prepared by ToolPinch from OPM leave year rules, the federal holiday schedule and NFC's payday pattern. It is not an official NFC or OPM document; confirm your pay dates in your earnings and leave statement.</p></section>
<nav class="mc-related-links" aria-label="Related tools"><h2>Related calculators</h2><a href="/tools/federal-pay-periods-2027">NFC pay period calendar 2027</a><a href="/tools/what-pay-period-is-it">What pay period is it?</a><a href="/tools/gs-pay-scale-2027">GS pay scale 2027</a><a href="/tools/federal-holidays-2027">Federal holidays 2027</a><a href="/tools/military-pay-dates-2027">Military pay dates 2027</a></nav>"""

faqs = [("Is there a printable 2027 federal pay calendar?", "Yes. This page has a free one-page PDF and image of the 2027 federal pay calendar with NFC paydays, federal holidays and pay period numbers."),
        ("When is the first federal payday in 2027?", "Monday, January 4, 2027 (pay period 25 of leave year 2026). The first payday for leave year 2027 is Monday, February 1, 2027."),
        ("How many federal paydays are there in 2027?", "26 NFC paydays fall in calendar year 2027, from January 4 to December 20."),
        ("Can I share this calendar?", "Yes. You can print it, post it on an intranet or share it in a newsletter or group. Please link back to this page so people can find updates."),
        ("Does this calendar apply to DFAS, IBC and GSA payroll?", "The pay periods and holidays apply to all executive branch employees. Paydays shown are NFC dates; other payroll providers may deposit on a different day.")]

page('2027-federal-pay-calendar', 'Printable 2027 Federal Pay Calendar (NFC) PDF | ToolPinch',
     'Free printable 2027 federal pay calendar: all NFC paydays, pay periods, federal holidays and the use-or-lose deadline on one page. PDF and image download.',
     'Printable 2027 Federal Pay Calendar', 'Free PDF download',
     'Every NFC payday, federal holiday and pay period for 2027 on one printable page.',
     ['Print-ready PDF', 'NFC paydays', 'Free to share'], calc, body, faqs, script)

# social preview: show the calendar itself when the page is shared
f = 'tools/2027-federal-pay-calendar.html'
h = open(f, encoding='utf-8').read()
h = h.replace('<meta property="og:image" content="https://www.toolpinch.com/assets/icon-512.png?v=31">',
              '<meta property="og:image" content="https://www.toolpinch.com/assets/2027-federal-pay-calendar.jpg"><meta property="og:image:width" content="2112"><meta property="og:image:height" content="1632">', 1)
assert '2027-federal-pay-calendar.jpg' in h
open(f, 'w', encoding='utf-8').write(h)
