"""Build the printable 2027 federal pay calendar.
Run from repo root: PYTHONPATH=scripts python3 scripts/build_fed_calendar_print.py && node scripts/render_fed_calendar.js
Writes scripts/out/fed-calendar-2027.html (print source); render_fed_calendar.js turns it into
downloads/2027-federal-pay-calendar.pdf and assets/2027-federal-pay-calendar.png."""
import calendar
import os
from fed_dates import periods, holidays, D, T

P26, P27 = periods(2026), periods(2027)
pay = {}
for n, s, e, d, o in P26 + P27:
    if d.year == 2027:
        pay[d] = (n, 'LY26' if (n, s) in [(x[0], x[1]) for x in P26] else 'LY27')
hol = holidays(2027)
starts = {s: n for n, s, e, d, o in P27}
assert len([d for d in pay]) == 26 and D(2027, 2, 1) in pay and D(2027, 1, 19) in pay

cal = calendar.Calendar(firstweekday=6)  # Sunday first, like federal pay periods
MN = [calendar.month_name[i] for i in range(13)]
months = ''
for m in range(1, 13):
    rows = ''
    for wk in cal.monthdatescalendar(2027, m):
        pp = starts.get(wk[0])
        rows += f'<tr><td class="pp">{pp if pp else ""}</td>'
        for d in wk:
            cls = []
            if d.month != m: cls.append('o')
            else:
                if d in pay: cls.append('pay')
                if d in hol: cls.append('hol')
            rows += f'<td class="{" ".join(cls)}">{d.day}</td>'
        rows += '</tr>'
    pd = [f'{d.day}' for d in sorted(pay) if d.month == m]
    months += (f'<div class="mo"><h3>{MN[m]}</h3><table><thead><tr><th class="pp">PP</th><th>S</th><th>M</th><th>T</th><th>W</th><th>T</th><th>F</th><th>S</th></tr></thead>'
               f'<tbody>{rows}</tbody></table><p>Paydays: {", ".join(pd)}</p></div>')
hol_list = ' · '.join(f'{d.strftime("%b")} {d.day} {n.replace(" (observed)", " 2028 (obs.)").replace(" Day", "").replace("Martin Luther King Jr.", "MLK").replace("Washington" + chr(39) + "s Birthday", "Presidents Day")}' for d, n in sorted(hol.items()))

html = f"""<!doctype html><html><head><meta charset="utf-8"><title>2027 Federal Pay Calendar</title><style>
@page{{size:letter landscape;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,Segoe UI,Helvetica,Arial,sans-serif;color:#16213a;background:#fff}}
.page{{width:11in;height:8.5in;padding:.32in .4in .28in;display:flex;flex-direction:column}}
header{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #16325c;padding-bottom:6px}}
h1{{margin:0;font-size:25px;letter-spacing:-.3px}}h1 span{{color:#1a7f5a}}.sub{{font-size:11.5px;color:#475569;margin-top:2px}}
.brand{{text-align:right;font-size:11px;color:#475569}}.brand b{{display:block;font-size:16px;color:#16325c}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px 18px;margin-top:8px;flex:1;align-content:space-between}}
.mo h3{{margin:0 0 3px;font-size:15px;color:#16325c}}.mo table{{width:100%;border-collapse:collapse;font-size:12.5px;text-align:center}}
.mo th{{font-weight:600;color:#64748b;font-size:9px;padding:1px 0}}.mo td{{padding:2px 0;height:21px}}
.mo td.o{{color:#cbd5e1}}.mo td.pay{{background:#1a7f5a;color:#fff;font-weight:700;border-radius:3px}}
.mo td.hol{{outline:1.6px solid #c0392b;outline-offset:-2px;border-radius:3px;color:#c0392b;font-weight:700}}.mo td.pay.hol{{color:#fff}}
.mo .pp{{color:#94a3b8;font-size:9.5px;width:18px}}.mo p{{margin:2px 0 0;font-size:10.5px;color:#334155}}
footer{{border-top:1px solid #cbd5e1;padding-top:5px;font-size:9.6px;color:#475569;display:flex;justify-content:space-between;gap:16px}}
.key span{{display:inline-block;width:11px;height:11px;border-radius:2px;vertical-align:-2px;margin:0 3px 0 10px}}.k1{{background:#1a7f5a}}.k2{{outline:1.6px solid #c0392b;outline-offset:-2px}}
.facts{{font-size:10px;color:#16213a;margin:6px 0 4px;line-height:1.45}}
</style></head><body><div class="page">
<header><div><h1>2027 Federal Pay Calendar <span>(NFC)</span></h1><div class="sub">Leave year 2027: Jan 10, 2027 – Jan 8, 2028 · 26 biweekly pay periods · paydays are NFC direct-deposit dates</div></div>
<div class="brand"><b>ToolPinch</b>toolpinch.com/tools/federal-pay-periods-2027</div></header>
<div class="grid">{months}</div>
<div class="facts"><b>Federal holidays 2027:</b> {hol_list}<br><b>Use-or-lose:</b> schedule excess annual leave by Sat, Nov 27, 2027 (end of PP 23). <b>Holiday-shifted paydays:</b> Jan 19, Feb 16, Jul 6, Oct 12 (Tuesday deposits).</div>
<footer><div class="key"><span class="k1"></span>NFC payday <span class="k2"></span>Federal holiday · PP = pay period starting that Sunday</div>
<div>Free from ToolPinch. Not an official NFC or OPM document; confirm pay dates in your earnings statement.</div></footer>
</div></body></html>"""
os.makedirs('scripts/out', exist_ok=True)
open('scripts/out/fed-calendar-2027.html', 'w', encoding='utf-8').write(html)
print('paydays', len(pay), 'holidays', len(hol))
