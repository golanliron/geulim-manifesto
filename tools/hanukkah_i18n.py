# -*- coding: utf-8 -*-
"""
בונה את hanukkah-en.html ו-hanukkah-ti.html מתוך hanukkah.html (העברית = המקור).
אחרי כל שינוי בעברית: python tools/hanukkah_i18n.py
"""
import io, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'hanukkah.html')

LANG_CSS = """
/* מעבר שפה */
.lang{position:absolute;top:14px;inset-inline-end:14px;z-index:5;display:inline-flex;gap:2px;padding:3px;border-radius:999px;
  background:rgba(255,255,255,.88);border:1px solid var(--line);box-shadow:0 4px 14px rgba(18,63,105,.10)}
.lang a,.lang span{display:block;padding:5px 12px;border-radius:999px;text-decoration:none;font-family:'Rubik','Noto Sans Ethiopic',sans-serif;
  font-size:13px;font-weight:700;line-height:1.3;color:var(--muted);white-space:nowrap}
.lang a:hover{color:var(--navy);background:rgba(18,63,105,.06)}
.lang span{background:var(--navy);color:#fff}
@media (max-width:440px){.lang{top:10px;inset-inline-end:10px}.lang a,.lang span{padding:4px 9px;font-size:12px}.hero{padding-top:52px}}
[dir=ltr] .step{flex-direction:row-reverse;justify-content:flex-end}
"""

def nav(cur):
    items = [('he', 'hanukkah.html', 'עברית'), ('en', 'hanukkah-en.html', 'English'), ('ti', 'hanukkah-ti.html', 'ትግርኛ')]
    out = ['<nav class="lang" aria-label="language">']
    for code, href, label in items:
        if code == cur:
            out.append('<span aria-current="true">%s</span>' % label)
        else:
            out.append('<a href="%s" hreflang="%s">%s</a>' % (href, code, label))
    out.append('</nav>')
    return ''.join(out)

COMMON_TAIL = {
    # עמודים בשפות אחרות: שורת ההזמנה רשאית להישבר (ארוכה יותר מהעברית)
    'en': ".invite{white-space:normal;text-wrap:balance;max-width:26em;font-size:clamp(16px,2.4vw,21px)}\n",
    'ti': ".invite{white-space:normal;text-wrap:balance;max-width:26em;font-size:clamp(16px,2.4vw,21px)}\n"
          "body{font-family:'Noto Sans Ethiopic','Rubik',sans-serif}\n"
          ":root{--head:'Noto Sans Ethiopic','Fredoka',sans-serif}\n"
          "h1{font-weight:800;letter-spacing:0}\n",
}

T = {
 'en': [
  ('<html lang="he" dir="rtl">', '<html lang="en" dir="ltr">'),
  ('<title>כל האור הזה הוא שלנו · חנוכה בגאולים</title>', '<title>All This Light Is Ours · Hanukkah at Geulim</title>'),
  ('content="קהילת הורי גאולים מזמינה לחגיגת חנוכה משפחתית בגאולים. יום חמישי 10.12, נר שביעי, החל מהשעה 17:00, בית הספר גאולים."',
   'content="The Geulim parents\' community invites you to a family Hanukkah celebration at Geulim. Thursday, December 10, seventh candle, from 17:00, Geulim School."'),
  ('content="כל האור הזה הוא שלנו · חנוכה בגאולים"', 'content="All This Light Is Ours · Hanukkah at Geulim"'),
  ('content="יום חמישי 10.12 · נר שביעי · החל מהשעה 17:00 · בית הספר גאולים"', 'content="Thursday, Dec 10 · Seventh candle · From 17:00 · Geulim School"'),
  ('<meta property="og:locale" content="he_IL">', '<meta property="og:locale" content="en_US">'),
  ('alt="בית הספר גאולים"', 'alt="Geulim School"'),
  ('<span class="t1">כל האור הזה</span><span class="t2">הוא שלנו</span>', '<span class="t1">All this light</span><span class="t2">is ours</span>'),
  ('<p class="invite">קהילת הורי גאולים מזמינה לחגיגת חנוכה משפחתית בגאולים</p>', '<p class="invite">The Geulim parents\' community invites you to a family Hanukkah celebration at Geulim</p>'),
  ('<small>יום חמישי</small>\n          <b>10.12</b>', '<small>Thursday</small>\n          <b>Dec 10</b>'),
  ('<em>נר שביעי</em>', '<em>Seventh candle</em>'),
  ('<small>החל מהשעה</small>', '<small>Starting at</small>'),
  ('<small>בית הספר</small>\n          <b>גאולים</b>', '<small>School</small>\n          <b>Geulim</b>'),
  ('<b>סדנת פנסים</b>', '<b>Lantern workshop</b>'),
  ('<b>משחקי אור ומהירות</b>', '<b>Light and speed games</b>'),
  ('<b>חץ וקשת</b>', '<b>Archery</b>'),
  ('<b>משחקי חשיבה ואסטרטגיה</b>', '<b>Thinking and strategy games</b>'),
  ('<b>משחקי עץ ענקיים</b>', '<b>Giant wooden games</b>'),
  ('<p>שירי חנוכה, הדלקת נרות משותפת<br>וכמובן, סופגניות!</p>', '<p>Hanukkah songs, a shared candle lighting<br>and of course, sufganiyot!</p>'),
  ('<h2>אישור הגעה</h2>', '<h2>RSVP</h2>'),
  ('<label for="name">שם מלא</label>', '<label for="name">Full name</label>'),
  ('<label for="phone">טלפון</label>', '<label for="phone">Phone</label>'),
  ('כיתה <small class="hint">אפשר לסמן כמה, לאחים</small>', 'Grade <small class="hint">you can pick more than one, for siblings</small>'),
  ('<label for="g1">א׳</label>', '<label for="g1">1</label>'), ('<label for="g2">ב׳</label>', '<label for="g2">2</label>'),
  ('<label for="g3">ג׳</label>', '<label for="g3">3</label>'), ('<label for="g4">ד׳</label>', '<label for="g4">4</label>'),
  ('<label for="g5">ה׳</label>', '<label for="g5">5</label>'), ('<label for="g6">ו׳</label>', '<label for="g6">6</label>'),
  ('כמה תגיעו <small class="hint">כולל מבוגרים וילדים</small>', 'How many are coming <small class="hint">adults and children</small>'),
  ('aria-label="עוד אחד"', 'aria-label="One more"'), ('aria-label="אחד פחות"', 'aria-label="One less"'),
  ('type="submit">שליחה</button>', 'type="submit">Send</button>'),
  ('<h3>תודה, נתראה!</h3>', '<h3>Thank you, see you there!</h3>'),
  ('<p>יום חמישי, 10.12 · נר שביעי · החל מהשעה 17:00</p>', '<p>Thursday, Dec 10 · Seventh candle · From 17:00</p>'),
  ('<footer>קהילת הורי גאולים</footer>', '<footer>Geulim Parents\' Community</footer>'),
  ("'נא למלא שם מלא'", "'Please enter your full name'"),
  ("'נא למלא מספר טלפון'", "'Please enter a phone number'"),
  ("'נא לבחור כיתה'", "'Please choose a grade'"),
  ("btn.textContent='שולחים...'", "btn.textContent='Sending...'"),
  ("btn.textContent='שליחה'", "btn.textContent='Send'"),
  ("'משהו לא עבד. אפשר לנסות שוב?'", "'Something went wrong. Please try again.'"),
  ("form:'hanukkah',", "form:'hanukkah',lang:'en',"),
 ],
 'ti': [
  ('<html lang="he" dir="rtl">', '<html lang="ti" dir="ltr">'),
  ('<title>כל האור הזה הוא שלנו · חנוכה בגאולים</title>', '<title>እዚ ኩሉ ብርሃን ናትና እዩ · ሓኑካ ኣብ ገኡሊም</title>'),
  ('content="קהילת הורי גאולים מזמינה לחגיגת חנוכה משפחתית בגאולים. יום חמישי 10.12, נר שביעי, החל מהשעה 17:00, בית הספר גאולים."',
   'content="ማሕበረሰብ ወለዲ ገኡሊም ናብ ስድራቤታዊ ጽምብል ሓኑካ ይዕድም። ሓሙስ 10.12፣ ሻውዓይ ሽምዓ፣ ካብ ሰዓት 17:00፣ ቤት ትምህርቲ ገኡሊም።"'),
  ('content="כל האור הזה הוא שלנו · חנוכה בגאולים"', 'content="እዚ ኩሉ ብርሃን ናትና እዩ · ሓኑካ ኣብ ገኡሊም"'),
  ('content="יום חמישי 10.12 · נר שביעי · החל מהשעה 17:00 · בית הספר גאולים"', 'content="ሓሙስ 10.12 · ሻውዓይ ሽምዓ · ካብ ሰዓት 17:00 · ቤት ትምህርቲ ገኡሊም"'),
  ('<meta property="og:locale" content="he_IL">', '<meta property="og:locale" content="ti_ER">'),
  ('family=Rubik:wght@400;500;700&', 'family=Rubik:wght@400;500;700&family=Noto+Sans+Ethiopic:wght@400;500;700;800&'),
  ('alt="בית הספר גאולים"', 'alt="ቤት ትምህርቲ ገኡሊም"'),
  ('<span class="t1">כל האור הזה</span><span class="t2">הוא שלנו</span>', '<span class="t1">እዚ ኩሉ ብርሃን</span><span class="t2">ናትና እዩ</span>'),
  ('<p class="invite">קהילת הורי גאולים מזמינה לחגיגת חנוכה משפחתית בגאולים</p>', '<p class="invite">ማሕበረሰብ ወለዲ ገኡሊም ናብ ስድራቤታዊ ጽምብል ሓኑካ ኣብ ገኡሊም ይዕድም</p>'),
  ('<small>יום חמישי</small>', '<small>ሓሙስ</small>'),
  ('<em>נר שביעי</em>', '<em>ሻውዓይ ሽምዓ</em>'),
  ('<small>החל מהשעה</small>', '<small>ካብ ሰዓት</small>'),
  ('<small>בית הספר</small>\n          <b>גאולים</b>', '<small>ቤት ትምህርቲ</small>\n          <b>ገኡሊም</b>'),
  ('<b>סדנת פנסים</b>', '<b>ዓውደ ስራሕ ፋኑስ</b>'),
  ('<b>משחקי אור ומהירות</b>', '<b>ጸወታታት ብርሃንን ቅልጣፈን</b>'),
  ('<b>חץ וקשת</b>', '<b>ቀስትን ፍላጻን</b>'),
  ('<b>משחקי חשיבה ואסטרטגיה</b>', '<b>ጸወታታት ሓሳብን ስትራተጂን</b>'),
  ('<b>משחקי עץ ענקיים</b>', '<b>ዓበይቲ ጸወታታት ዕንጨይቲ</b>'),
  ('<p>שירי חנוכה, הדלקת נרות משותפת<br>וכמובן, סופגניות!</p>', '<p>ደርፍታት ሓኑካ፣ ብሓባር ሽምዓ ምውላዕ<br>ከምኡ ድማ ሱፍጋንዮት!</p>'),
  ('<h2>אישור הגעה</h2>', '<h2>ከምትመጹ ኣፍልጡና</h2>'),
  ('<label for="name">שם מלא</label>', '<label for="name">ምሉእ ሽም</label>'),
  ('<label for="phone">טלפון</label>', '<label for="phone">ተሌፎን</label>'),
  ('כיתה <small class="hint">אפשר לסמן כמה, לאחים</small>', 'ክፍሊ <small class="hint">ንኣሕዋት ልዕሊ ሓደ ክትመርጹ ትኽእሉ</small>'),
  ('<label for="g1">א׳</label>', '<label for="g1">1</label>'), ('<label for="g2">ב׳</label>', '<label for="g2">2</label>'),
  ('<label for="g3">ג׳</label>', '<label for="g3">3</label>'), ('<label for="g4">ד׳</label>', '<label for="g4">4</label>'),
  ('<label for="g5">ה׳</label>', '<label for="g5">5</label>'), ('<label for="g6">ו׳</label>', '<label for="g6">6</label>'),
  ('כמה תגיעו <small class="hint">כולל מבוגרים וילדים</small>', 'ክንደይ ክትመጹ ኢኹም <small class="hint">ዓበይትን ቆልዑን ሓዊስኩም</small>'),
  ('aria-label="עוד אחד"', 'aria-label="+1"'), ('aria-label="אחד פחות"', 'aria-label="-1"'),
  ('type="submit">שליחה</button>', 'type="submit">ተመዝገቡ</button>'),
  ('<h3>תודה, נתראה!</h3>', '<h3>ተመዝጊብኩም!</h3>'),
  ('<p>יום חמישי, 10.12 · נר שביעי · החל מהשעה 17:00</p>', '<p>ሓሙስ 10.12 · ሻውዓይ ሽምዓ · ካብ ሰዓት 17:00</p>'),
  ('<footer>קהילת הורי גאולים</footer>', '<footer>ማሕበረሰብ ወለዲ ገኡሊም</footer>'),
  ("'נא למלא שם מלא'", "'በጃኹም ምሉእ ሽም ጽሓፉ'"),
  ("'נא למלא מספר טלפון'", "'በጃኹም ቁጽሪ ተሌፎን ጽሓፉ'"),
  ("'נא לבחור כיתה'", "'በጃኹም ክፍሊ ምረጹ'"),
  ("btn.textContent='שולחים...'", "btn.textContent='...'"),
  ("btn.textContent='שליחה'", "btn.textContent='ተመዝገቡ'"),
  ("'משהו לא עבד. אפשר לנסות שוב?'", "'ጌጋ ኣጋጢሙ። በጃኹም ደጊምኩም ፈትኑ።'"),
  ("form:'hanukkah',", "form:'hanukkah',lang:'ti',"),
 ],
}

def with_nav(html, cur):
    if '/* מעבר שפה */' not in html:
        html = html.replace('</style>', LANG_CSS + '</style>', 1)
    import re
    html = re.sub(r'<nav class="lang".*?</nav>\n?', '', html, flags=re.S)
    anchor = '<section class="hero">\n'
    assert anchor in html
    return html.replace(anchor, anchor + '      ' + nav(cur) + '\n', 1)

src = io.open(SRC, encoding='utf-8').read()
src = with_nav(src, 'he')
io.open(SRC, 'w', encoding='utf-8', newline='\n').write(src)

for lang, pairs in T.items():
    html = src
    for a, b in pairs:
        if a not in html:
            sys.exit('[%s] missing: %s' % (lang, a[:70]))
        html = html.replace(a, b)
    html = with_nav(html, lang)
    html = html.replace('</style>', COMMON_TAIL[lang] + '</style>', 1)
    out = os.path.join(ROOT, 'hanukkah-%s.html' % lang)
    io.open(out, 'w', encoding='utf-8', newline='\n').write(html)
    import re
    left = re.findall(r'[֐-׿]+', re.sub(r'<style>.*?</style>|value="[^"]*"|<nav class="lang".*?</nav>', '', html, flags=re.S))
    print(lang, 'ok', '· Hebrew left:', left)
