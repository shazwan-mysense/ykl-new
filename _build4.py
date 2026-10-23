#!/usr/bin/env python3
"""Round 4: the devices page with the client's model-support tables, plus the
new device and problem pages. Run after _build.py, _build2.py and _build3.py."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
g = {'__file__': os.path.join(HERE, '_build3.py')}
exec(open('_build3.py', encoding='utf-8').read(), g)
phero, sec_head, write = g['phero'], g['sec_head'], g['write']
PROCESS, WA, ARROW, PLUS = g['PROCESS'], g['WA'], g['ARROW'], g['PLUS']
detail, aside_block = g['detail'], g['aside_block']

MODELS = json.load(open('models.json', encoding='utf-8'))
# the client's list has an obvious typo in one iPhone row
for slug in MODELS:
    MODELS[slug]['rows'] = [['iPhone 18 Pro' if m == 'Phone 18 Pro' else m, y, n]
                            for m, y, n in MODELS[slug]['rows']]

def table(slug, open_rows=6):
    """Model support table. Long lists sit behind a disclosure so the page stays
    scannable; the rows are still in the DOM for search engines either way."""
    d = MODELS[slug]; rows = d['rows']
    def tr(r):
        return (f'<tr><th scope="row">{r[0]}</th><td>{r[1]}</td>'
                f'<td><code>{r[2]}</code></td></tr>')
    head = '<thead><tr><th scope="col">Model</th><th scope="col">Years</th><th scope="col">Model numbers</th></tr></thead>'
    if len(rows) <= open_rows:
        body = ''.join(tr(r) for r in rows)
        return f'<div class="mtable"><table>{head}<tbody>{body}</tbody></table></div>'
    shown = ''.join(tr(r) for r in rows[:open_rows])
    rest  = ''.join(tr(r) for r in rows[open_rows:])
    return (f'<div class="mtable"><table>{head}<tbody>{shown}</tbody></table>'
            f'<details class="mtable-more"><summary>Show all {len(rows)} {d["label"]} models we support</summary>'
            f'<table>{head}<tbody>{rest}</tbody></table></details></div>')

DEVICES = [
 dict(page=None, slug='macbook-air', img='macbook-air.png', title='MacBook Air repair',
      blurb='M1 through the latest M-series, and every Intel body before them. Screens, batteries, keyboards, trackpads, speakers, charging ports, board-level work and storage upgrades.',
      chips=['Cracked or flickering screen','Swollen battery','Keys repeating','Trackpad will not click','Will not power on','Liquid damage','Charging port','SSD upgrade']),
 dict(page=None, slug='macbook-pro', img='macbook-float-cut.png', title='MacBook Pro repair',
      blurb='13&quot;, 14&quot;, 15&quot; and 16&quot;, Touch Bar models included. Display assemblies, backlight and flexgate faults, Touch Bar and Touch ID, logic board repair and thermal work.',
      chips=['Stage light along the bottom','Touch Bar not responding','Touch ID failed','No power','Kernel panics','Swollen battery','Fan noise','Liquid damage']),
 dict(page='macbook-neo-repair.html', slug='macbook-neo', img='dev-macbook-neo.png', title='MacBook Neo repair',
      blurb='The 13&quot; A18 Pro MacBook Neo. We take it in for screen, battery, keyboard, port and board-level work on the same bench and to the same standard as every other Mac.',
      chips=['Cracked screen','Battery health','Keyboard fault','Charging port','Will not power on','Liquid damage']),
 dict(page='imac-repair.html', slug='imac', img='imac-yellow-cut.png', title='iMac repair',
      blurb='21.5&quot;, 24&quot; and 27&quot;, including the 4K and 5K Retina models and the iMac Pro. Display panels, power supplies, logic boards, fusion-drive to SSD conversions and memory upgrades.',
      chips=['Lines across the display','Will not power on','Buzzing sound','Burning smell','Slow or freezing','Hard drive fault','Power supply','SSD upgrade']),
 dict(page=None, slug='mac-mini', img='dev-macmini.png', title='Mac mini repair',
      blurb='Every Mac mini from the 2005 A1103 to the current M-series. Power faults after a surge, no display output, storage upgrades and port repair.',
      chips=['Will not power on','No display output','No video after a surge','Port repair','Storage upgrade','Runs hot']),
 dict(page='ipad-repair.html', slug='ipad', img='ipad-hero.png', title='iPad repair',
      blurb='iPad, Air, mini and Pro. Glass and digitiser, full screen replacement, batteries, charging ports, speakers, logic board repair and liquid damage recovery.',
      chips=['Cracked glass','Touch not responding','Battery drains fast','Will not charge','No sound','Water damage','Logic board fault']),
 dict(page='iphone-repair.html', slug='iphone', img='dev-iphone.png', title='iPhone repair',
      blurb='iPhone 6 through the current generation, plus SE and the e models. Screens, batteries, charging ports, rear glass and board-level repair including reball.',
      chips=['Cracked screen','Touch not responding','Green or white screen','Battery health','Will not charge','Rear glass','No sound on calls','Water damage']),
 dict(page='apple-studio-display-repair.html', slug='studio-display', img='dev-studio-display.png', title='Apple Studio Display repair',
      blurb='The 27&quot; 5K Studio Display. Panel faults, backlight problems, power and board-level repair, done in-house rather than sent away.',
      chips=['No picture','Backlight failure','Lines on the panel','Will not power on','Speaker or camera fault']),
]

def devices_page():
    b = phero('Devices', 'Apple devices we repair',
              'Mac, iPad, iPhone and Studio Display. Every model below is one we take in, with the exact model numbers we support.',
              art='mac-lineup.png', script='every model,<br>every year')
    blocks = ''
    for i, d in enumerate(DEVICES):
        band = ' sec--band' if i % 2 == 0 else ''
        chips = ''.join(f'<span>{c}</span>' for c in d['chips'])
        more = (f'<a class="arrow-link" href="{d["page"]}">More on {d["title"].lower()} {ARROW}</a>') if d.get('page') else ''
        blocks += f'''
<section class="sec sec--tight{band}" id="{d['slug']}">
  <div class="wrap">
    <div class="dev-block">
      <div class="dev-block-art rv"><img src="assets/img/{d['img']}" alt="{d['title']}" loading="lazy"></div>
      <div class="dev-block-copy">
        <h2 class="h2 h2--sub mask"><span>{d['title']}</span></h2>
        <p class="lead rv" style="--d:.08s">{d['blurb']}</p>
        <div class="sym rv" style="--d:.14s">{chips}</div>
        <div class="dev-block-cta rv" style="--d:.2s">
          <a class="btn btn--wa" href="{WA}" target="_blank" rel="noopener">Get a free quote</a>
          {more}
        </div>
      </div>
    </div>
    {table(d['slug'])}
  </div>
</section>
'''
    body = b + blocks + '''
<section class="sec">
  <div class="wrap split">
    <div class="split-media rv"><img src="assets/img/ykl-work-3.jpg" alt="YKL technician working on a logic board under a microscope" loading="lazy"></div>
    <div class="split-copy">
      <h2 class="h2 mask"><span>We repair boards, not just swap parts</span></h2>
      <p class="rv" style="--d:.1s">Plenty of shops will tell you a logic board is dead and quote you for a new one. We put it under the microscope first. Micro-soldering, component replacement and BGA reballing are done here, at our own bench, which is why Macs written off elsewhere often leave here working.</p>
      <ul class="ticks rv" style="--d:.16s">
        <li>Board-level diagnosis on every no-power case</li>
        <li>A quote before anything is opened, and no fix means no charge</li>
        <li>Full function test before you collect</li>
      </ul>
      <a class="btn rv" style="--d:.22s" href="mac-logicboard-repair.html">About logic board repair</a>
    </div>
  </div>
</section>
'''
    write('devices.html', 'Apple Devices We Repair | Model Support List | YKL Mac Fix',
          'Every Mac, iPad, iPhone and Studio Display model we repair, with model numbers and years. Free diagnosis, no fix no charge, in Petaling Jaya and Publika.',
          body)

devices_page()
print('devices.html rebuilt with', sum(len(MODELS[d['slug']]['rows']) for d in DEVICES), 'model rows across', len(DEVICES), 'devices')
