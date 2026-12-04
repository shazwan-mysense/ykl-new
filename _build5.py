#!/usr/bin/env python3
"""Round 4: the client's long-form problem copy. New pages for Touch Bar,
Touch ID, iMac, iPhone, iPad, Studio Display and MacBook Neo, and the client's
own wording dropped into the four pages that already existed.
Run last: python3 _build.py && _build2.py && _build3.py && _build4.py && _build5.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
g = {'__file__': os.path.join(HERE, '_build4.py')}
exec(open('_build4.py', encoding='utf-8').read(), g)
phero, sec_head, write = g['phero'], g['sec_head'], g['write']
PROCESS, WA, ARROW, PLUS = g['PROCESS'], g['WA'], g['ARROW'], g['PLUS']
detail, aside_block, table = g['detail'], g['aside_block'], g['table']

def ul(items):
    return '<ul class="ticks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

# ---------------------------------------------------------------- Touch Bar
detail('mac-touch-bar-repair.html',
 '<a href="services.html">Mac Repair</a><span>/</span>Touch Bar',
 'MacBook Touch Bar replacement',
 'Flickering, odd colours, or a Touch Bar that shows a picture but will not respond to touch. Diagnosed free, and no fix means no charge.',
 'ykl-touch-bar.jpg', 'flicker gone,<br>touch back',
 ['Touch Bar not responding','Touch Bar flickering','Yellow, green or white display','Display but no touch',
  'Touch but no display','Intermittent display','Ghost touch','Physical damage','Completely blank'],
 """<h2>Is your MacBook Touch Bar not working properly?</h2>
<p>Is your MacBook Touch Bar flickering, displaying unusual colours, or not responding to touch? These are the faults we see most:</p>
""" + ul(['Touch Bar not working or responding','Touch Bar flickering','Yellow, green, white or distorted display',
          'Touch Bar responds to touch but has no display','Touch Bar displays normally but does not respond to touch',
          'Touch Bar showing intermittent or inconsistent display','Ghost touch, where the bar reacts on its own',
          'Physical damage to the Touch Bar',
          'Touch Bar completely blank or unresponsive']) + """
<h2>A faulty Touch Bar can affect the rest of the machine</h2>
<p>In some cases a faulty Touch Bar or related hardware issue can contribute to a kernel panic, which makes your MacBook restart or shut down unexpectedly.</p>
<p>If your MacBook is restarting on its own and the Touch Bar is misbehaving at the same time, have the device diagnosed properly rather than treating the two as separate problems.</p>
<h2>Professional Touch Bar replacement</h2>
<p>Our trained technicians replace MacBook Touch Bars using proper repair procedures. The job usually takes around three to four hours, depending on the model and the condition of the device.</p>
<p>We inspect and test the Touch Bar after replacement so the display, the touch response and the related functions are all working before the machine goes back to you.</p>""",
 'MacBook Touch Bar Replacement | YKL Mac Fix',
 'Flickering, unresponsive or discoloured MacBook Touch Bar, replaced and tested. Free diagnosis, no fix no charge, in Petaling Jaya and Publika.',
 faq=[('How long does a Touch Bar replacement take?','Usually around three to four hours, depending on the MacBook model and the condition of the device.'),
      ('My Touch Bar lights up but will not respond. Is that still the Touch Bar?','Often yes, but not always. Display without touch and touch without display are different faults, and one of them can sit on the board rather than the bar. The free diagnosis tells us which.'),
      ('Could the Touch Bar be causing my MacBook to restart?','It can. A faulty Touch Bar or related hardware can contribute to a kernel panic. If you are getting unexpected restarts alongside Touch Bar problems, have both looked at together.')])

# ---------------------------------------------------------------- Touch ID
detail('mac-touch-id-repair.html',
 '<a href="services.html">Mac Repair</a><span>/</span>Touch ID',
 'MacBook Touch ID repair',
 'Touch ID that will not read your fingerprint, or has stopped working altogether. It is a serialised part, so it needs the right procedure rather than a straight swap.',
 'ykl-touch-id.jpg', 'paired parts,<br>done properly',
 ['Fingerprint not recognised','No response from the sensor','Cannot unlock with Touch ID',
  'Cannot authenticate with Touch ID','Touch ID stopped suddenly','Sensor feels loose'],
 """<h2>Is your MacBook Touch ID not working?</h2>
<p>Are you unable to use Touch ID on your MacBook? Does it fail to recognise your fingerprint even after you place your finger on the sensor again and again? The common faults are:</p>
""" + ul(['Touch ID fails to recognise your fingerprint','Touch ID does not respond when you place your finger on the sensor',
          'Unable to unlock your MacBook using Touch ID','Unable to use Touch ID for authentication',
          'Touch ID suddenly stops working']) + """
<h2>Touch ID needs special handling</h2>
<p>A faulty Touch ID may be the sensor itself or related hardware. The important part is that MacBook Touch ID components are serialised and paired to the logic board of that specific machine. That makes Touch ID replacement different from an ordinary component swap: it needs the right part, the right procedure and the right calibration.</p>
<p>Touch ID replacement may need to be obtained through Apple-authorised service channels and carried out by a qualified repair provider.</p>
<h2>What we do</h2>
<p>Our technicians inspect the MacBook, diagnose the Touch ID fault and advise you on the appropriate repair. If a part has to come through a channel we cannot source, we will tell you that plainly rather than attempt a swap that will not pair.</p>""",
 'MacBook Touch ID Repair | YKL Mac Fix',
 'Touch ID that will not recognise your fingerprint or has stopped responding. Diagnosed free in Petaling Jaya and Publika.',
 faq=[('Why is Touch ID not just a part swap?','The Touch ID component is serialised and paired to that specific logic board at the factory. Fitting an unpaired one does not restore the function, so it needs the right part and the right calibration.'),
      ('Can you repair it, or does it have to go to Apple?','We diagnose it and tell you honestly. Some Touch ID work needs parts obtained through Apple-authorised service channels, and where that is the case we will say so rather than take the job on regardless.'),
      ('Will the rest of my MacBook still work?','Yes. A failed Touch ID does not stop you using the machine; you just lose fingerprint unlock and authentication until it is repaired.')])

print('touch bar + touch id written')

# ---------------------------------------------------------------- iMac
imac_body = phero('<a href="devices.html">Devices</a><span>/</span>iMac', 'iMac repair and upgrades',
  'Lines across the display, an iMac that will not power on, or one that has simply got slow. Diagnosed free, and no fix means no charge.',
  art='gal-3-before.jpg', script='lines gone,<br>power back')
imac_body += ('''
<section class="sec sec--airy sec--band">
  <div class="wrap rich">
    <div class="prose rv">
      <h2>iMac screen lines and cracks</h2>
      <p>iMac screen damage can happen for several reasons:</p>
      ''' + ul(['Physical impact or an accidental knock','Cracked or damaged screen','Internal display failure','Overheating',
                'Graphics or other hardware faults','Display cable or connection problems','Backlight failure','General wear and tear']) + '''
      <p>Display problems tend to get worse over time and can end with a screen that is completely unusable, so it is worth having lines or flicker looked at early.</p>

      <h2>Five signs your iMac power supply may be failing</h2>
      <h3>1. The iMac will not turn on</h3>
      <p>It does not power on even on a working outlet. That can point at the power supply.</p>
      <h3>2. A burning or popping smell</h3>
      <p>A burning or popping smell from the iMac can mean an internal power supply failure or damaged components. Stop using it.</p>
      <h3>3. The power button does nothing</h3>
      <p>Pressing the button produces no response at all. Sometimes that is the button itself, but the power supply should be checked too.</p>
      <h3>4. An unusual buzzing sound</h3>
      <p>A soft or unusual buzz can indicate an electrical or power supply problem. Left alone it can lead to further internal damage.</p>
      <h3>5. A shock when you touch the case</h3>
      <p>If you feel a tingle or a shock from the metal body, stop using the iMac and have it inspected immediately. That can mean an electrical or grounding fault.</p>

      <h2>What we repair</h2>
      <p>Power problems can come from several internal components: a failed power supply, failed capacitors, the logic board, or other power-related parts. We diagnose which before recommending anything.</p>
      ''' + ul(['iMac screen replacement','iMac power supply replacement','iMac logic board repair','SSD and RAM upgrades',
                'Hardware diagnostics','Fusion Drive to solid-state conversion','Speaker and audio repair']) + '''
      <h2>Upgrades</h2>
      <p>If your iMac has become slow or struggles with everyday work, an upgrade often makes more difference than a repair. Depending on the model we can fit an SSD or add memory, which improves how quickly it starts, how it handles several apps at once, and how it feels day to day.</p>
      <p>Repairs are carried out in-house using quality replacement parts, and parts used in eligible repairs are covered by warranty.</p>
      <h2>Where to bring it</h2>
      <p>YKL Mac Fix, Petaling Jaya, Section 14, or KL Mac Solutions at Publika, Kuala Lumpur. Bring the iMac in for a proper diagnosis and we will tell you what it needs.</p>
    </div>
    ''' + aside_block() + '''
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    ''' + sec_head('models', 'iMac models we support', tier='sub') + '''
    ''' + table('imac') + '''
  </div>
</section>
''' + PROCESS)
write('imac-repair.html', 'iMac Repair &amp; Upgrades in Malaysia | YKL Mac Fix',
      'iMac screen lines, power supply failure, logic board repair and SSD upgrades. Free diagnosis, no fix no charge, in Petaling Jaya and Publika.',
      imac_body)

# ---------------------------------------------------------------- iPhone
iphone_body = phero('<a href="devices.html">Devices</a><span>/</span>iPhone', 'iPhone repair you can count on',
  'Broken screen, weak battery, or a charging port that will not cooperate. Most repairs are done the same day, and if we cannot fix it you do not pay.',
  art='svc-iphone.jpg', script='same day,<br>most jobs')
iphone_body += ('''
<section class="sec sec--airy sec--band">
  <div class="wrap rich">
    <div class="prose rv">
      <h2>Professional iPhone repair in Malaysia</h2>
      <p>From cracked screens and weak batteries to charging problems and other hardware faults, our team is experienced in diagnosing and repairing a wide range of iPhone models. Whether your iPhone has a damaged display, a battery that drains quickly, charging issues or another hardware fault, we diagnose it properly before recommending the repair.</p>
      <p>Many repairs are completed the same day, depending on the model, parts availability and how complex the job is. Your data stays on your device throughout, unless a reset is specifically required by the repair.</p>

      <h2>Common screen problems</h2>
      ''' + ul(['Screen not responding to touch','Touchscreen unresponsive or insensitive','Screen flickering or flashing',
                'Cracked or shattered screen','White screen','Green or yellow screen','Lines across the display',
                'Abnormal colours','Partial or complete loss of touch']) + '''
      <p>We assess the iPhone before recommending a screen replacement, and we focus on proper installation, testing and calibration so the replacement display performs as it should. Every screen replacement is tested afterwards to confirm touch response, display quality, Face ID, the proximity sensor and the other relevant functions are working.</p>

      <h2>How to check whether your screen is genuine</h2>
      <p>Apple provides a built-in way to check the parts and service history of your iPhone:</p>
      <p><b>Settings &rarr; General &rarr; About &rarr; Parts &amp; Service History</b></p>
      <p>Depending on the model and iOS version, this shows information about the display and other replaced components, and marks a recognised Apple component as &ldquo;Genuine&rdquo;. It lets you verify the repair from the phone itself rather than taking the repairer&rsquo;s word for it.</p>

      <h2>Glass only, where the display is sound</h2>
<p>A cracked front does not always mean a new screen. If there is no line across the picture and no dead pixel, the display underneath has survived and we replace the glass alone, which is the cheaper of the two repairs. A line or a dead pixel means the display itself is damaged and the screen is replaced instead. The free diagnosis tells you which one you are paying for.</p>
<p><img src="assets/img/ykl-iphone-glass.jpg" alt="Cracked iPhone glass before a glass-only replacement" loading="lazy"></p>
<h2>What a battery replacement changes</h2>
<p>An iPhone 13 Pro Max that came in at 72 per cent maximum capacity, with iOS already warning that the battery was significantly degraded. These two screens are the same phone, twenty minutes apart.</p>
<div class="ba">
  <figure class="ba-i"><span class="ba-tag">Before</span><img src="assets/img/ba-battery-iphone-before.jpg" alt="Maximum capacity 72 per cent, with the degraded battery warning" loading="lazy"><figcaption>Maximum capacity 72 per cent, with the degraded battery warning</figcaption></figure>
  <figure class="ba-i"><span class="ba-tag ba-tag--a">After</span><img src="assets/img/ba-battery-iphone-after.jpg" alt="Maximum capacity 100 per cent, warning gone" loading="lazy"><figcaption>Maximum capacity 100 per cent, warning gone</figcaption></figure>
</div>
<p class="ba-cap">Service History also moved from Service to Genuine after the swap.</p>
<h2>How long a screen replacement takes</h2>
      <p>Up to about two hours, depending on the model and the condition of the device.</p>
      <h3>1. Pre-repair diagnostics, 5 to 10 minutes</h3>
      <p>We check the condition of the phone and confirm which functions are working before the replacement starts.</p>
      <h3>2. Screen replacement, 30 to 45 minutes</h3>
      ''' + ul(['Carefully removing the existing display','Dismantling the required components','Removing the old waterproof adhesive',
                'Cleaning off the adhesive residue','Installing the replacement screen','Reapplying the appropriate adhesive',
                'Reassembling the iPhone']) + '''
      <h3>3. Post-repair testing and configuration, 10 to 15 minutes</h3>
      <p>The phone is tested again to confirm the new display and the related functions work, and the appropriate repair configuration is carried out so the replacement is recognised by the device.</p>
      <p>The actual time can vary with the model, the condition of the phone and anything else the diagnosis turns up.</p>
    </div>
    ''' + aside_block() + '''
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    ''' + sec_head('models', 'iPhone models we support', tier='sub') + '''
    ''' + table('iphone') + '''
  </div>
</section>
''' + PROCESS)
write('iphone-repair.html', 'iPhone Repair in Petaling Jaya &amp; Publika | YKL Mac Fix',
      'iPhone screen replacement, battery, charging port and board-level repair. Most jobs same day, free diagnosis, no fix no charge.',
      iphone_body)

# ---------------------------------------------------------------- Apple Watch
# Added 4 Dec 2026: Apple Watch glass repair (client brief: "no line, no dead pixel").
# Hero photo: assets/img/ykl-watch-glass.jpg  (cropped to landscape in v2.css)
watch_body = phero('<a href="devices.html">Devices</a><span>/</span>Apple Watch', 'Apple Watch glass repair',
  'Cracked or chipped front glass on your Apple Watch. If the display underneath still works, we replace the glass alone. Diagnosed free, and no fix means no charge.',
  art='ykl-watch-glass.jpg', script='new glass,<br>same watch')
watch_body += ('''
<section class="sec sec--airy sec--band">
  <div class="wrap rich">
    <div class="prose rv">
      <h2>Glass only, when the display is sound</h2>
      <p>On an Apple Watch the glass sits over the display rather than being one part with it, so a cracked front does not always mean a new screen. If the picture underneath still looks normal, the display has survived and we replace the glass alone, which is the cheaper repair.</p>
      ''' + ul(['The glass is cracked or chipped, but the picture looks normal',
                'No line across the display',
                'No dead pixel, black patch or stuck colour',
                'Touch still responds where you tap']) + '''
      <p>If all of that is true, it is a glass repair. You get that answer at the free diagnosis, before any price is agreed.</p>
      <p><img src="assets/img/ykl-watch-glass-2.jpg" alt="Apple Watch with cracked glass, ready for a glass-only repair" loading="lazy"></p>
      <h2>When it is more than the glass</h2>
      <p>A line across the picture, a dead pixel or a dark patch means the display itself is damaged, and new glass alone will not fix it. We check for this before quoting, so you are never charged for a glass repair that would not solve the problem, and we tell you plainly what the options are.</p>

      <h2>Do not wait too long</h2>
      <p>Cracks tend to spread, and broken edges can catch your skin. Getting the glass replaced while the display underneath is still undamaged keeps it a glass-only repair.</p>

      <h2>What happens at the counter</h2>
      ''' + ul(['Free diagnosis of the glass, the display and touch response',
                'A clear quote before any work starts',
                'The cracked glass replaced at our own bench',
                'Display and touch tested before you collect']) + '''
    </div>
    ''' + aside_block() + '''
  </div>
</section>
''' + PROCESS)
write('apple-watch-repair.html', 'Apple Watch Glass Repair in Petaling Jaya &amp; Publika | YKL Mac Fix',
      'Cracked Apple Watch glass replaced on its own when the display underneath is undamaged. No line, no dead pixel: glass only. Free diagnosis, no fix no charge.',
      watch_body)

# ---------------------------------------------------------------- iPad
ipad_body = phero('<a href="devices.html">Devices</a><span>/</span>iPad', 'iPad repair',
  'Glass, screen, battery, charging port and logic board. The same bench and the same free diagnosis we give a Mac.',
  art='ykl-ipad-bench-full.jpg', script='glass only,<br>where we can')
ipad_body += ('''
<section class="sec sec--airy sec--band">
  <div class="wrap rich">
    <div class="prose rv">
      <h2>iPad glass replacement</h2>
      <p>The rule is simple. If there is no line across the picture and no dead pixel, the display underneath is sound and the glass alone is replaced. A line or a dead pixel means the LCD itself is damaged and that is replaced instead.</p>
      <p>On most iPads the glass and the digitiser are one part and the LCD underneath is another. If the LCD survived the drop we replace the glass and digitiser only, which costs less than a full screen. The free diagnosis is what tells us which of the two you actually need.</p>
      <p><img src="assets/img/ykl-ipad-glass.jpg" alt="iPad with cracked front glass and a clean picture underneath, the glass-only case" loading="lazy"></p>
      <h2>iPad screen replacement</h2>
      <p>Where the display itself is damaged, cracked through, showing lines or not responding to touch in places, the screen assembly is replaced and tested for touch response and display quality before you collect.</p>
      <p><img src="assets/img/ykl-ipad-lcd.jpg" alt="iPad display showing vertical lines, the case that needs an LCD replacement" loading="lazy"></p>
      <h2>iPad backlight paper repair</h2>
      <p>A pale cloudy patch or a dark blotch on an otherwise working screen is usually the backlight paper behind the LCD, not the LCD itself. It diffuses the light across the panel, and once it is creased or stained the mark shows on every bright image. Where the panel is sound we replace the paper rather than the screen, which is the cheaper repair of the two.</p>
      <p><img src="assets/img/ykl-backlight-ipad.jpg" alt="iPad screen showing a backlight paper fault as a pale cloudy patch" loading="lazy"></p>
      <h2>iPad battery replacement</h2>
      <p>Draining by lunchtime, shutting down before it reaches zero, or swelling against the glass. iPad batteries are glued in, so the job takes longer than a MacBook, but the process and the free diagnosis are the same.</p>
      <h2>iPad charging port replacement</h2>
      <p>A port that only charges at an angle, charges slowly, or has stopped charging altogether. We test with a known-good cable and charger first, because a surprising number of these turn out to be the cable.</p>
      <h2>iPad logic board repair</h2>
      <p>No power, no charge, stuck on the Apple logo, or liquid damage. Board-level work is done here under the microscope rather than sent away, which is why an iPad written off elsewhere is worth a second opinion.</p>
      <h2>Before you bring it in</h2>
      <p>Back it up if it still powers on. Screen and battery work does not touch your data, but a backup costs nothing and removes the only real risk in the process.</p>
    </div>
    ''' + aside_block() + '''
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    ''' + sec_head('models', 'iPad models we support', tier='sub') + '''
    ''' + table('ipad') + '''
  </div>
</section>
''' + PROCESS)
write('ipad-repair.html', 'iPad Repair in Petaling Jaya &amp; Publika | YKL Mac Fix',
      'iPad glass, screen, battery, charging port and logic board repair. Free diagnosis, no fix no charge.',
      ipad_body)

print('imac + iphone + ipad written')

# ---------------------------------------------------------------- Studio Display
detail('apple-studio-display-repair.html',
 '<a href="devices.html">Devices</a><span>/</span>Apple Studio Display',
 'Apple Studio Display repair',
 'Panel faults, backlight problems and power failures on the 27-inch 5K Studio Display, repaired in-house rather than sent away.',
 'svc-studio-display.jpg', 'repaired here,<br>not shipped out',
 ['No picture','Backlight failure','Lines across the panel','Will not power on','Flickering',
  'Speaker or camera fault','Dark patches','Stuck on a colour'],
 """<h2>A display is worth repairing</h2>
<p>The Studio Display is an expensive piece of glass, and the usual advice when one fails is to replace the whole unit. We would rather open it. Most of the faults we see are a panel, a backlight circuit or a power stage, and all three are repairable.</p>
<h2>What we see most</h2>
<p>No picture at all with the machine clearly awake. A backlight that has gone, leaving a very dim image you can only see at an angle. Lines or bands across the panel. A display that will not power on. Intermittent flicker that gets worse as it warms up.</p>
<h2>How we work on it</h2>
<ul class="ticks">
  <li>Full diagnosis before any quote, and no fix means no charge</li>
  <li>Panel and backlight replacement</li>
  <li>Board-level repair of the power and display circuits under the microscope</li>
  <li>Speaker, microphone and camera faults</li>
  <li>Extended testing before you collect, not a single power-on</li>
</ul>
<h2>Bring it in</h2>
<p>Walk in at YKL Mac Fix in Section 14, Petaling Jaya, or KL Mac Solutions at Publika. If carrying a 27-inch display across town is not practical, message us and we will arrange collection.</p>""",
 'Apple Studio Display Repair in Malaysia | YKL Mac Fix',
 'Apple Studio Display panel, backlight and power repair, done in-house. Free diagnosis, no fix no charge, in Petaling Jaya and Publika.',
 faq=[('Is a Studio Display actually repairable?','Yes. Most of the faults we see are the panel, the backlight circuit or a power stage, and all three can be repaired rather than replacing the whole unit.'),
      ('What does the diagnosis cost?','Nothing, and if we cannot fix it there is nothing to pay for the repair.'),
      ('Can you collect it?','Yes. A 27-inch display is awkward to carry, so message us on WhatsApp and we will arrange it.')])

# ---------------------------------------------------------------- MacBook Neo
detail('macbook-neo-repair.html',
 '<a href="devices.html">Devices</a><span>/</span>MacBook Neo',
 'MacBook Neo repair',
 'The 13-inch A18 Pro MacBook Neo, taken in on the same bench and to the same standard as every other Mac we work on.',
 'ykl-work-1.jpg', 'newest model,<br>same bench',
 ['Cracked screen','Battery health','Keyboard fault','Trackpad will not click','Charging port',
  'Will not power on','Liquid damage','Speaker fault'],
 """<h2>A new model, the same process</h2>
<p>The MacBook Neo is recent enough that most shops have not seen many yet. Ours has. It goes through exactly the process every other Mac does: a free diagnosis, a written quote before anything is opened, the repair at our own bench, a full function test, and no charge if we cannot fix it.</p>
<h2>What we take in</h2>
<ul class="ticks">
  <li>Screen replacement, cracked glass and display faults</li>
  <li>Battery replacement and charging problems</li>
  <li>Keyboard and trackpad repair</li>
  <li>Charging port and connector repair</li>
  <li>Board-level diagnosis and micro-soldering where the machine will not power on</li>
  <li>Liquid damage recovery</li>
</ul>
<h2>On parts for a new model</h2>
<p>Parts for the newest machines can take longer to source than parts for a model that has been out for years. We will tell you the realistic timeline at the quote stage rather than after you have left the device with us.</p>""",
 'MacBook Neo Repair in Malaysia | YKL Mac Fix',
 'MacBook Neo 13-inch A18 Pro repair: screen, battery, keyboard, ports and board-level work. Free diagnosis, no fix no charge.',
 faq=[('Do you already work on the MacBook Neo?','Yes. It goes through the same diagnosis, quote and testing process as every other Mac on our bench.'),
      ('Will parts take longer for a new model?','They can. Parts for the newest machines are harder to source than for models that have been out for years, and we give you a realistic timeline with the quote rather than afterwards.'),
      ('Is the warranty the same?','Selected repairs and upgrades carry up to 3 years of warranty, with the exact term stated on your invoice.')])

print('studio display + macbook neo written')
