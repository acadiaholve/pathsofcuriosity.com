import math, random
from kitlib import *
def trace(kind, amp, seed, t0=.55, noise=.13):
    r = random.Random(seed); n = 240; out = []; prev = 0
    for k in range(n):
        t = k / (n - 1); prev = .35 * prev + r.gauss(0, noise); y = prev; d = t - t0
        if kind == "chirp" and -.34 < d < .05:
            u = d + .34; env = (u / .34) ** 1.6 if d <= 0 else math.exp(-d / .012)
            y += amp * env * math.sin(2 * math.pi * (9 * u + 34 * u * u))
        if kind == "blip": y += amp * math.exp(-(d / .018) ** 2) * math.cos(d * 90)
        if kind == "hum": y += amp * math.sin(2 * math.pi * 16 * t)
        if kind == "rumble": y += amp * math.exp(-(d / .22) ** 2) * math.sin(2 * math.pi * 3.2 * t)
        if kind == "arches" and .2 < t < .85: y += amp * (abs(math.sin(math.pi * (t - .2) / .13)) - .4)
        out.append(max(-1.15, min(1.15, y)))
    return "M" + " ".join(f"{8 + k * 224 / (n - 1):.1f},{39 - y * 31:.1f}" for k, y in enumerate(out))
WORDS = {None: "noise only", "chirp": "a wiggle that speeds up and grows, then stops", "faint": "a faint wiggle that speeds up and grows, then stops", "blip": "one sharp spike", "late": "one sharp spike, later than North’s", "hum": "a steady, even hum the whole time", "rumble": "a few slow, wide waves", "arches": "a row of rounded arches"}
# time, north (kind, size), south (kind, size), signal?, AI said signal?, note
S = [
 ("1:02 AM", (None, 0), (None, 0), 0, 0, "Plain noise at both sites."),
 ("1:47 AM", ("blip", 1), (None, 0), 0, 0, "A spike in North only. Something bumped one detector."),
 ("2:19 AM", ("chirp", .95), ("chirp", .85), 1, 1, "Clear. Same shape, same moment, both sites."),
 ("3:05 AM", ("hum", .5), (None, 0), 0, 0, "A steady hum in North only, like electrical equipment."),
 ("4:30 AM", ("blip", .9), ("late", .9), 0, 0, "Spikes at both sites, but at different moments. A coincidence."),
 ("5:12 AM", (None, 1), (None, 1), 0, 0, "Noisier than card 1, but still only noise."),
 ("6:38 AM", ("chirp", .7), ("chirp", .8), 1, 1, "Clear. Same shape, same moment, both sites."),
 ("8:21 AM", ("chirp", .4), ("chirp", .36), 1, 0, "The AI missed it. It’s faint, but it’s at both sites at the same moment. Your team’s meeting is about this one."),
 ("9:55 AM", ("rumble", .75), (None, 0), 0, 0, "Slow waves in North only, like wind or a passing truck."),
 ("11:16 AM", (None, 0), ("arches", .9), 0, 1, "The AI got it wrong. South only, and a shape the AI had never been trained on."),
 ("1:40 PM", ("chirp", .65), ("chirp", .55), 1, 1, "Clear. Same shape, same moment, both sites."),
 ("3:33 PM", ("chirp", .8), (None, 0), 0, 0, "The tricky one. The right shape, but in North only, so it fails the test."),
]
sig = [i for i, s in enumerate(S, 1) if s[3]]; ai = [i for i, s in enumerate(S, 1) if s[4]]
assert sig == [3, 7, 8, 11] and ai == [3, 7, 10, 11]
def strip(i, side, k):
    kind, amp = k; late = kind == "late"; nz = .19 if (kind is None and amp) else .13
    d = trace("blip" if late else kind, amp, i * 10 + (side == "South"), .82 if late else (.3 if i == 5 else .55 + (.007 if side == "South" else 0)), nz)
    w = WORDS["faint" if kind == "chirp" and amp < .5 else kind]
    return f'<div class="strip"><p>{side}</p><svg viewBox="0 0 240 78" role="img" aria-label="{side} detector: {w}"><path d="M8,39H232" class="zero"/><path d="{d}" class="wave"/></svg></div>'
W = {1: "Passes", 0: "Doesn’t pass"}
KIT = dict(q=4, title="Signal or Noise?", series="Science & Discovery", time="45 minutes, or 30 without the video and card sort",
 fits="Physics, astronomy, earth and space science, statistics, computer science",
 lead="Two detectors listen for ripples from colliding stars and black holes, but trucks and wind shake them too. Students sort the readings, check an AI’s picks, then decide whether to announce a faint signal to the world.",
 goals=["Use evidence from two detectors to tell a signal from noise", "Explain why scientists try to prove themselves wrong", "Decide when there is enough evidence to announce a discovery"],
 case_name="The mission", card_name="Reading cards", before="Play the video clip once. Check that the wavy lines on pages 6 and 7 print clearly.",
 standards="NGSS HS-PS4 (waves and information) and the practices of analyzing data and arguing from evidence · CCSS ELA SL.9-10.1, SL.11-12.1, SL.9-10.3 and SL.11-12.3 · ASCA M 6, B-LS 1 and B-LS 7",
 steps=[(5, "Watch", "Play Dr. Michael Zevin on glitches and the volunteers who spot them. Start at 17:37 and stop at 22:16."),
  (3, "Read the mission", "Hand it out and read it together. Check that everyone knows the three-part test for a signal."),
  (8, "Sort", "Give each group the 12 reading cards. They sort them into “passes the test” and “doesn’t pass,” and mark their choices on the student sheet."),
  (5, "Check the AI", f"Write the AI’s picks on the board: cards {AND(ai)}. Then read out the answers from page 3. Groups count what they found and what the AI found."),
  (3, "Prepare", "Hand out the role cards. The meeting is about card 8. Everyone picks two facts to use and one question to ask someone else."),
  (12, "Hold the science meeting", "All groups meet at once. In minutes: lead scientist opens (1), the other five speak (1 each), everyone asks questions (2), the lead reads the twist card and the group reacts (2), the lead decides (2)."),
  (2, "Share", "Each group says A, B or C and gives one reason. Tally the choices on the board."),
  (7, "Talk and write", "Use two questions from page 4. Students finish the last part of their sheet.")],
 short="Skip the video and the sort. Read the mission, look at cards 3, 8 and 10 together, then go straight to the meeting.",
 homework="assign Dr. Daniel Whiteson’s episode (34 minutes). His team once spent six months checking a new particle that turned out to be luck.",
 video=("MH7-1Nl-oYw", 1057),
 answers=table(["Card", "The test", "The AI’s pick", "Why"], [[i, W[s[3]], W[s[4]] + ("" if s[3] == s[4] else " <strong>(wrong)</strong>"), s[5]] for i, s in enumerate(S, 1)], "key") + '''
<h3>What the count shows</h3><p>Four cards pass the test. The AI found three, missed one (card 8) and picked one by mistake (card 10).</p>
<ul><li>Card 12 fools many people. It has the perfect shape, but the second detector saw nothing. That’s why there are two.</li>
<li>Card 10 fooled the AI because it had never seen that shape. People are often good at saying “that’s odd.”</li>
<li>Card 8 passes the test, but passing isn’t proof. Noise can sometimes line up by luck. In the meeting, <strong>nobody knows the answer</strong>, and that’s how it is for real scientists too.</li></ul>
<h3>If a student can’t see the readings</h3><p>Read this out for each card.</p><p class="desc">Where a site isn’t named, it shows only noise. <strong>1.</strong> Noise at both. <strong>2.</strong> North: a sharp spike. <strong>3.</strong> Both: a wiggle that speeds up and grows, at the same moment. <strong>4.</strong> North: a steady hum. <strong>5.</strong> Both: a sharp spike, but South’s comes later. <strong>6.</strong> Stronger noise at both. <strong>7.</strong> Same as card 3. <strong>8.</strong> Same as card 3, but very faint at both. <strong>9.</strong> North: slow, wide waves. <strong>10.</strong> South: a row of rounded arches. <strong>11.</strong> Same as card 3. <strong>12.</strong> North: a wiggle that speeds up and grows.</p>''',
 groups=["lead scientist, astronomer, data scientist and skeptic. The lead scientist also keeps time.", "add the detector engineer.", "add the science communicator."],
 pair="one person argues for announcing card 8 and one against. Then agree on what to do together.",
 talk=[("Card 12 had the right shape. Why isn’t that enough?", "only one detector saw it, and a real signal would reach both."),
  ("What did people do better than the AI, and what would the AI do better?", "people notice new shapes; the AI can look at thousands of readings without a break."),
  ("What do you lose by announcing too early? What do you lose by waiting?", "trust, if you’re wrong; the chance for telescopes to look, if you wait."),
  ("Where else should people try hard to prove themselves wrong?", "news stories, medicine, court cases, or a rumor about a friend.")],
 real=f'''<p>The observatory, the readings and the numbers on the role cards are made up. The drawings are simple versions of real data.</p>
<ul><li>LIGO really has two detectors, in Washington and Louisiana, about 3,000 km apart. A real signal reaches both within 10 milliseconds, while local shaking shows up at only one ({a("https://www.ligo.caltech.edu/page/ligo-detectors", "LIGO’s dual detectors")}).</li>
<li>In 2010, a few LIGO scientists secretly put a fake signal into the data to test the team. The others checked it for six months and had a paper ready before they were told ({a("https://ligo.org/blind-injection/", "the story from LIGO")}). The first real one came in 2015.</li>
<li>Anyone can help sort real glitches at {a("https://www.zooniverse.org/projects/zooniverse/gravity-spy", "Gravity Spy")}, the project Dr. Zevin helped start.</li></ul>''',
 case_title="The mission: listen for black holes",
 case=lead('''<h3>Where you are</h3><p>You work at the Tandem Observatory. When two black holes collide, they send ripples through space called <strong>gravitational waves</strong>. By the time the ripples reach Earth, they’re tiny.</p>''') + '''
<h3>The problem</h3><p>Your detectors are so sensitive that they also feel wind, trucks and far-off earthquakes. That’s <strong>noise</strong>. A short burst of it is called a <strong>glitch</strong>, and a glitch can look exciting.</p>
<h3>Your two detectors</h3><p>North and South are thousands of kilometers apart. A truck near North can’t shake South. A real ripple from space passes through both.</p>
<h3>First, try it yourself</h3><p>You get 12 readings. Each one shows about a second at North and the same second at South. A reading could be a <strong>signal</strong> only if it passes all three parts of the test:</p>
<ol class="rule ruleol"><li>It shows up in <strong>both</strong> detectors.</li><li>It happens at the <strong>same moment</strong>.</li><li>It has the <strong>same shape</strong>: wiggles that get faster and taller, then stop.</li></ol>
<h3>Then your team makes a choice</h3><p>One faint reading may be a discovery. What will you do?</p>''' + abc(("Announce it now.", "Tell the world."), ("Share it quietly.", "Ask other observatories to look while you keep checking."), ("Don’t announce it.", "It isn’t strong enough yet.")) + '<p class="small">This observatory and its readings are made up for this activity.</p>',
 cards=[(f"Reading cards {k+1} to {k+6}", grid([f'<h3>Card {i} <span class="at">{s[0]}</span></h3>' + strip(i, "North", s[1]) + strip(i, "South", s[2]) for i, s in list(enumerate(S, 1))[k:k+6]])) for k in (0, 6)],
 roles=[
 ("Lead scientist", "You run the meeting and make the final choice.", "Your job", ["Give each person one minute. Then everyone asks questions for two.", "The meeting is about card 8, the faint one the AI missed.", "Another observatory may have seen it too, and could announce first.", "Read out the twist card. Then choose A, B or C, and say what you’re giving up."],
  "Open with", "“Card 8 could be a discovery, or it could be nothing. What do we do?”", "Good questions to ask", "“How could we be fooling ourselves?” “What can we check by tomorrow?”",
  "Dr. Brian O’Shea leads a supercomputing center. As a student, he asked a professor for a research job and offered to do it for free."),
 ("Astronomer", "You think card 8 may be real.", "What you know", ["It passes all three parts of the test.", "The wiggles get faster and taller, just as they should when two objects spiral together.", "If the objects are neutron stars, telescopes might catch a flash of light, but it fades fast.", "A faint signal can simply mean that it came from far away."],
  "Start with", "“I think this one is worth taking seriously, because…”", "Be ready for", "“Are you seeing it because you want to see it?”",
  "Dr. Michael Zevin studies how black holes form. He calls himself a “stellar paleontologist,” because he studies the fossils that stars leave behind."),
 ("Data scientist", "You built the AI and you know the odds.", "What you know", ["The AI missed card 8. It was trained mostly on strong signals.", "It also got card 10 wrong, because it had never seen that shape.", "By pure luck, noise at both sites could match this well about once every five years.", "You’ve been listening for one month."],
  "Start with", "“Here’s how likely it is that this is just luck…”", "Be ready for", "“If your AI missed it, why should we trust the AI at all?”",
  "Dr. Daniel Whiteson studied physics and loves to code. He uses machine learning to look for new particles."),
 ("Skeptic", "Your job is to find the mistake before anyone else does.", "What you know", ["Card 12 looked perfect too, and it was only at one site.", "People see patterns in noise all the time.", "If you announce it and you’re wrong, fewer people will believe you next time.", "Being a skeptic isn’t being negative. It protects the team."],
  "Start with", "“Before we celebrate, let’s try to prove this wrong…”", "Be ready for", "“What would convince you?”",
  "Dr. Whiteson’s team spent six months trying to explain away a “new particle.” Then they opened the data they had saved, and it wasn’t there."),
 ("Detector engineer", "You keep the detectors running. You know what makes them shake.", "What you know", ["At 8:21, both detectors were working normally.", "A truck passed North at 8:14, seven minutes before card 8.", "The ground sensors at both sites were quiet at 8:21.", "You’d need two days to check every part of the machine."],
  "Start with", "“I checked the machines, and here’s what I found…”", "Be ready for", "“Can you promise it wasn’t the detector?”",
  "Dr. Noah Kurinsky builds quantum sensors to look for dark matter. He caught the research bug doing a high school science project."),
 ("Science communicator", "You explain the work to the public. You also keep time.", "Your job", ["Tell each speaker when they have 10 seconds left.", "People remember a headline longer than a correction.", "Once, you can stop the meeting and ask a question. Someone has to answer it before anyone goes on.", "At the end, tell the class what your team decided."],
  "Start with", "“If we announce this today, the headline will be…”", "Speaking order", "Lead, astronomer, data scientist, skeptic, engineer, you (1 minute each). Questions (2). Twist card (2). Lead decides (2).",
  "Dr. Zevin works at a planetarium. He once helped a chef design a space-themed menu.")],
 sheet1=("Can you spot the signal?", NAMES + '''<h3>1. Sort the readings</h3><p>Write P for passes the test or N for doesn’t pass. Fill in your group’s column first. Your teacher will give you the other two.</p>''' + sort_table(["Our group", "The AI", "Answer"]) +
  "<h3>2. Count</h3>" + table(["", "Us", "The AI"], [["Found, out of 4", "", ""], ["Missed", "", ""], ["Picked by mistake", "", ""]], "sort count3") + f'''<h3>3. Look closer</h3><p>Pick one card that was hard to sort. What made it hard?</p>{LINE*2}'''),
 sheet2=("The science meeting", f'''<p><strong>My role:</strong></p>{LINE}<h3>4. Listen for the strongest points</h3>{boxes("Card 8 is real", "Card 8 could be a mistake")}
<h3>5. What our team decided</h3>''' + ticks("A. Announce it now", "B. Share it quietly and keep checking", "C. Don’t announce it") + "<p>What would you check next? Check any you chose.</p>" + ticks("Every part of both detectors", "How often luck alone makes a match like this", "Whether another observatory saw it", "Whether someone new, who doesn’t know our answer, agrees") + f"<p>The reason for our choice:</p>{LINE}<p>What we’re giving up by choosing it:</p>{LINE}" + own("The next time I read about a big discovery, I’ll ask…")))
