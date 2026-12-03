#!/usr/bin/env python3
"""Round 5: the client's own wording for the four MacBook problem pages that
still carried my September copy. Their text, with the emoji section markers
dropped and em-dash clauses split into sentences to match the house style.
Runs last and rewrites those four pages."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
g = {'__file__': os.path.join(HERE, '_build5.py')}
exec(open('_build5.py', encoding='utf-8').read(), g)
detail, ul = g['detail'], g['ul']

# ---------------------------------------------------------------- keyboard + trackpad
detail('mac-keyboard-trackpad-repair.html',
 '<a href="services.html">Mac Repair</a><span>/</span>Keyboard &amp; trackpad',
 'MacBook keyboard and trackpad replacement',
 'Keys that repeat, keys that do nothing, or a trackpad that will not click. Diagnosed free, and no fix means no charge.',
 'ykl-bench-1-full.jpg', 'keys that<br>actually work',
 ['Letters repeating','A key or row is dead','Keys typing by themselves','Sticky keyboard',
  'Trackpad will not click','Cursor jumping','No haptic feedback','Not right since a spill'],
 """<h2>Having problems with your MacBook keyboard?</h2>
<p>Is your MacBook keyboard behaving strangely? Are some keys not registering when you type, producing duplicate characters, or feeling sticky?</p>
<p>Whether the keyboard has been damaged by a liquid spill or has simply developed a fault, our experienced technicians are ready to diagnose it and tell you what it needs.</p>
<h3>Fast keyboard replacement</h3>
<p>Our MacBook Air and MacBook Pro keyboard replacement service is typically completed within three to four hours, depending on the model and the extent of the damage.</p>
<h3>A full keyboard replacement is not always necessary</h3>
<p>Based on our experience, not every keyboard issue needs the whole keyboard replaced. In some cases the problem is only a damaged or faulty key cap, and replacing that one key cap restores the key and saves you the cost of a full replacement. We recommend having the MacBook inspected before you commit to the larger job.</p>
<h3>Common MacBook keyboard problems</h3>
""" + ul(['Letters or characters repeating unexpectedly','Letters or characters not appearing when a key is pressed',
          'Letters or characters typing automatically','Keys feeling sticky or difficult to press',
          'Keys responding inconsistently','Keyboard not working properly after a liquid spill',
          'Certain keys completely failing to respond']) + """
<p>These can occur on various MacBook, MacBook Air and MacBook Pro models, depending on the model and the condition of the device.</p>

<h2>Is your MacBook trackpad not working properly?</h2>
<p>Is the trackpad malfunctioning, difficult to click, or completely unresponsive? The faults we see most are:</p>
""" + ul(['Trackpad does not click or respond','Cursor moves erratically or unexpectedly',
          'Trackpad unresponsive to touch or clicks','Trackpad feels stiff or difficult to press',
          'Cracked or physically damaged trackpad','No haptic feedback when clicking',
          'Intermittent or inconsistent response']) + """
<h3>Fast and professional trackpad replacement</h3>
<p>Our trained technicians replace MacBook Air and MacBook Pro trackpads, with most replacements completed within an hour, depending on the model and the condition of the device. We follow proper Apple repair procedures and recommended service practices so the trackpad is installed correctly and working as it should.</p>
<h3>Why people bring trackpads to us</h3>
""" + ul(['Trained technicians','Professional repair procedures','Fast replacement service',
          'MacBook Air and MacBook Pro support','Quality replacement parts','Thorough testing after the repair']) + """
<h3>One thing worth checking first</h3>
<p>On most MacBooks the battery sits directly under the trackpad, and a swollen battery presses upward until the click mechanism has nowhere left to travel. We check the battery before quoting you for a trackpad, because that is often the actual repair.</p>""",
 'MacBook Keyboard &amp; Trackpad Replacement | YKL Mac Fix',
 'Repeating keys, dead keys, sticky keys and trackpads that will not click. Most jobs in hours. Free diagnosis, no fix no charge.',
 faq=[('How long does a keyboard replacement take?','Typically three to four hours, depending on the model and the extent of the damage. A trackpad is usually within an hour.'),
      ('Do I always need the whole keyboard replaced?','No. Sometimes it is a single damaged key cap, and replacing that restores the key and saves you the cost of a full keyboard. We inspect before recommending the larger job.'),
      ('My trackpad will not click. Is that the trackpad?','Often it is the battery. On most MacBooks it sits directly under the trackpad, and when it swells the click has nowhere to go. We check that first.')])

# ---------------------------------------------------------------- logic board
detail('mac-logicboard-repair.html',
 '<a href="services.html">Mac Repair</a><span>/</span>Logic board repair',
 'MacBook logic board repair',
 'Board-level diagnosis, micro-soldering and reballing. Our goal is to repair the board you have rather than sell you a new one.',
 'ykl-motherboard.jpg', 'under the<br>microscope',
 ['Cannot turn on','Shuts down or restarts','Keeps restarting','Does not charge',
  'Liquid or water damage','Burning smell','Becomes unusually hot','No display'],
 """<h2>MacBook logic board problems? We can help.</h2>
<p>Is your MacBook Air, MacBook Pro or MacBook Neo experiencing serious hardware problems? Whether it will not turn on, restarts unexpectedly, or has suffered liquid damage, our technicians can diagnose and repair a wide range of logic board faults.</p>
<h3>Common signs of a logic board problem</h3>
""" + ul(['MacBook cannot turn on','MacBook suddenly shuts down or restarts','MacBook keeps restarting automatically',
          'MacBook does not charge or power on','Liquid or water damage','Burning smell coming from the MacBook',
          'MacBook becomes unusually hot','No display, or other hardware-related issues']) + """
<h3>Professional logic board repair</h3>
<p>At YKL Mac Fix our MacBook Air and MacBook Pro logic board repairs are carried out by trained and experienced technicians with more than ten years of repair experience. We perform detailed diagnostics to identify the source of the problem and determine the most appropriate repair.</p>
<p>Our goal is to repair the existing logic board wherever possible, rather than immediately replacing the whole board. That can reduce the cost of the repair and, depending on the condition of the device, let you keep the data already on it.</p>
<h3>Liquid damage and other board faults</h3>
<p>If your MacBook has been exposed to water or another liquid, have it inspected as soon as possible. Continuing to power on or use a liquid-damaged MacBook can cause further damage to the internal components.</p>
<p>If you notice a burning smell, unexpected restarts, or the machine suddenly stops powering on, a professional diagnosis is the right next step.</p>
<h3>Be honest about what happened</h3>
<p>Liquid, a bad charger, a power surge, a drop. Whatever it was, tell us. It narrows the search considerably, which means a faster diagnosis and a lower bill. Nobody here is going to judge a spilled coffee.</p>
<h3>When it is not worth it</h3>
<p>Sometimes it is not. If the damage is spread across the board, or the cost of repair approaches the value of the machine, we will tell you that plainly at the quote stage. The diagnosis is still free and there is nothing to pay if we cannot fix it.</p>""",
 'MacBook Logic Board Repair &amp; Micro-Soldering | YKL Mac Fix',
 'Board-level MacBook repair by technicians with over ten years of experience. Micro-soldering, reballing and liquid damage recovery. Free diagnosis, no fix no charge.',
 faq=[('Another shop said the board cannot be repaired. Can you check?','Yes, and it costs nothing to look. Our goal is to repair the board you have rather than replace it, which is a different skill set from swapping parts.'),
      ('How long does board repair take?','Usually one to three working days. Fault tracing takes time, and we test under load afterwards rather than just powering the machine on once.'),
      ('Will I keep my data?','Often yes. Repairing the existing board rather than replacing it is part of why. We will tell you up front if a fault puts your data at risk.')])

# ---------------------------------------------------------------- speaker
detail('mac-speaker-audio-repair.html',
 '<a href="services.html">Mac Repair</a><span>/</span>Speaker &amp; audio',
 'MacBook speaker replacement',
 'Cracking, distorted or rattling sound. Most speaker replacements are done within the hour.',
 'ykl-speaker-audio.jpg', 'sound, sorted',
 ['Cracking or distorted sound','Rattling or buzzing','Sounds muffled','Volume unusually low',
  'One side not working','Distorts at high volume','Intermittent audio','Microphone not picking up'],
 """<h2>Is your MacBook speaker cracking or distorting?</h2>
<p>Does the speaker produce a cracking, distorted or rattling sound when you play music, videos or other audio?</p>
<p>A damaged speaker diaphragm is one of the common causes. MacBook speakers are not normally repairable at component level, so replacing the speaker is usually the right solution rather than trying to rescue the existing one.</p>
<h3>Professional speaker replacement</h3>
<p>Our trained and experienced technicians replace MacBook speakers using proper repair procedures. Most replacements are completed within an hour, depending on the model and the condition of the device. Afterwards we test the audio output to confirm the speakers are working properly.</p>
<h3>Common MacBook speaker problems</h3>
""" + ul(['Cracking or distorted sound','Rattling or buzzing noises','Speaker sounds muffled',
          'Audio volume unusually low','One side of the speaker not working',
          'Sound distorts at higher volume','Speaker produces intermittent audio']) + """
<h3>What usually caused it</h3>
<p>Most failed Mac speakers were not played too loud. They were damaged by liquid, which corrodes the coil, or by a battery swelling against the speaker enclosure. Distortion only above a certain volume usually means the driver itself; distortion at every volume more often points at the audio circuitry on the board.</p>
<h3>Before you book</h3>
<p>Try another audio source and check the output device in System Settings first. Software accounts for a fair share of the audio faults people bring in, and if that is all it is we will tell you and send you home without a bill.</p>""",
 'MacBook Speaker &amp; Audio Repair | YKL Mac Fix',
 'Cracking, distorted, muffled or one-sided MacBook speakers replaced, most within the hour. Free diagnosis, no fix no charge.',
 faq=[('How long does a speaker replacement take?','Most are completed within an hour, depending on the model and the condition of the device.'),
      ('Can the speaker be repaired rather than replaced?','MacBook speakers are not normally repairable at component level, so replacement is usually the right call. We will say so if yours is an exception.'),
      ('Could this be software?','Often, yes. Check the output device in System Settings first. If that is all it is, there is nothing to pay.')])

# ---------------------------------------------------------------- water damage
detail('mac-water-damage-repair.html',
 '<a href="services.html">Mac Repair</a><span>/</span>Water damage recovery',
 'MacBook water damage repair',
 'Act quickly. Disconnect the charger, do not power it on, and get it to a bench. Water damage repairs can carry a 90-day warranty, confirmed after the diagnosis, and if we cannot fix it you do not pay.',
 'ykl-water-damage-full.jpg', 'faster is<br>cheaper',
 ['Spilled water or coffee','Worked at first, then died','Screen went dark','Keys stopped responding',
  'Fans running constantly','Switches off randomly','Charges but will not boot','Burnt smell'],
 """<h2>Water damaged your MacBook?</h2>
<p>Has your MacBook, MacBook Air or MacBook Pro been exposed to water or a spilled liquid? Is it no longer turning on after the incident?</p>
<h3>Act quickly to minimise further damage</h3>
<p>If your MacBook has been exposed to liquid, immediately disconnect the charger and do not try to turn the device back on.</p>
<p>If you can, place the MacBook in a tent position so excess liquid drains away from the internal components, and bring it to a water damage specialist as soon as possible for proper inspection.</p>
<h3>Professional water damage repair</h3>
<p>We provide water damage diagnosis and repair for MacBook, MacBook Air and MacBook Pro. Our technicians inspect and diagnose the device to identify the extent of the liquid damage and work out which components need repair or replacement. After the diagnosis you get an estimated repair timeframe before we proceed.</p>
<h3>Logic board damage</h3>
<p>Liquid can damage the logic board and other internal components. In many cases <a href="mac-logicboard-repair.html">logic board repair</a> is what restores the machine, and that is part of what we offer for liquid-damaged devices rather than something we send away.</p>
<h3>90-day warranty</h3>
<p>Water damage repairs can come with a 90-day warranty on the applicable repair. Not every case qualifies, so the technician confirms the cover with your quote once the board has been inspected. If we are unable to repair your water-damaged MacBook, you do not pay for the repair.</p>
<h3>Common causes of MacBook water damage</h3>
""" + ul(['Spilled water','Spilled tea','Spilled coffee','Spilled soft drink','Spilled juice','Spilled milk',
          'Spilled beer','Spilled whisky','Air conditioner leaking','MacBook exposed to rain',
          'Water bottle leaking in your bag','Water spilled while cleaning','MacBook dropped into water']) + """
<p>Liquid damage can happen any time. If your MacBook gets wet, stop using it and bring it in for inspection. The sooner it is looked at, the better the chance of preventing further damage.</p>
<h3>One thing that does not work</h3>
<p>Rice. It absorbs a little surface moisture and leaves starch dust in the ports. The liquid that matters is already between the board and its components, and corrosion keeps spreading while the machine sits in a bowl.</p>""",
 'MacBook Water Damage Repair | 90-Day Warranty | YKL Mac Fix',
 'Spilled on your MacBook? Professional liquid damage diagnosis and repair, with up to a 90-day warranty. If we cannot fix it, you do not pay.',
 faq=[('It still works. Do I need to bring it in?','Yes, ideally today. Corrosion continues after the liquid dries, so machines that survive the spill often fail days or weeks later.'),
      ('Should I put it in rice?','No. Rice only touches surface moisture and leaves dust in the ports. Disconnect the charger, do not power it on, stand it in a tent position and bring it in.'),
      ('What if you cannot repair it?','Then you do not pay for the repair. Where the case qualifies, our water damage service carries a 90-day warranty on the work we do, and the technician confirms that with your quote.')])

print("the client's copy is now on all four MacBook problem pages")
