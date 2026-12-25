from kitlib import *
# age, why they came, what the nurse sees, AI score, got sepsis?, teacher note
CARDS = [
 (71, "Lung infection", "Fever, breathing fast. Seems confused about where she is.", 88, 1, "Several warning signs at once."),
 (34, "Broken ankle", "In pain, but joking with his sister.", 15, 0, "No sign of infection."),
 (19, "Flu", "High fever and a racing heart. Sitting up and asking for food.", 82, 0, "A false alarm at every line. The numbers look bad, but the patient looks well."),
 (58, "Bladder infection", "Shivering. Says she has never felt this awful.", 71, 1, "Shivering and feeling terrible are warning signs."),
 (45, "Kidney stone", "Strong pain and a fast heartbeat.", 52, 0, "Pain can speed up the heart."),
 (80, "Fell at home", "Bruised arm. His daughter says, “He isn’t himself today.”", 44, 1, "The hard one. The clue came from family, and the AI can’t hear it."),
 (27, "Asthma", "Breathing fast, but better after medicine.", 66, 0, "Fast breathing has another cause here."),
 (62, "Infected cut on his foot", "Foot is red and hot. Dizzy when he stands up.", 64, 1, "A small infection can turn into sepsis."),
 (22, "Food poisoning", "Throwing up and thirsty. Heart a little fast.", 48, 0, "Unwell, but got better with fluids."),
 (50, "Chest pain", "Heart tests are normal. Feels fine now, but worried.", 41, 0, "Needed care, but not for sepsis."),
 (39, "Bad headache", "Resting in a dark room. The pain is easing.", 22, 0, "No sign of infection."),
 (66, "Small cut on her hand", "Needs two stitches. Reading a book.", 8, 0, "Clear no."),
]
sick = [i for i, c in enumerate(CARDS, 1) if c[4]]
def at(line):
    al = [i for i, c in enumerate(CARDS, 1) if c[3] >= line]; hit = [i for i in al if i in sick]
    return len(al), len(hit), len(al) - len(hit), len(sick) - len(hit)
assert sick == [1, 4, 6, 8] and at(40) == (9, 4, 5, 0) and at(60) == (5, 3, 2, 1) and at(80) == (2, 1, 1, 3)
SCORES = ", ".join(f"card {i} = {c[3]}" for i, c in enumerate(CARDS, 1))
KIT = dict(q=1, title="The Trust Question", series="Mind, Body & Living Systems", time="45 minutes, or 30 without the video and card sort",
 fits="Biology, health science, statistics, computer science, advisory",
 lead="A hospital has an AI that warns when a patient may be getting dangerously sick. Students choose which patients to check first, compare their picks with the AI, then hold a team meeting to decide when its alarm should ring.",
 goals=["Weigh two kinds of mistakes: a missed case and a false alarm", "Use evidence to choose where an alarm should be set", "Explain what a person can notice that an AI can’t"],
 case_name="The situation", card_name="Patient cards", before="Play the video clip once. It mentions patients dying, so think about whether anyone in class needs a heads-up.",
 standards="CCSS ELA SL.9-10.1, SL.11-12.1, SL.9-10.3 and SL.11-12.3 · ASCA M 6, B-LS 1 and B-LS 7",
 steps=[(6, "Watch", "Play Dr. Gabriel Wardi on sepsis and the AI his hospital uses. Start at 6:14 and stop at 11:28."),
  (3, "Read the situation", "Hand it out and read it together. Check that everyone can explain a missed case and a false alarm."),
  (7, "Choose four", "Give each group the 12 patient cards. The nurses can check only four patients right now. Groups choose which four and mark them on the student sheet."),
  (6, "Check the AI", "Write the AI’s scores on the board from page 3, then read out who had sepsis. Groups fill in the table for alarm lines 40, 60 and 80."),
  (3, "Prepare", "Hand out the role cards. Everyone picks two facts to use and one question to ask someone else."),
  (12, "Hold the team meeting", "All groups meet at once. In minutes: hospital leader opens (1), the other five speak (1 each), everyone asks questions (2), the leader reads the twist card and the group reacts (2), the leader decides (2)."),
  (2, "Share", "Each group says which line it chose and one rule it added. Tally the lines on the board."),
  (6, "Talk and write", "Use two questions from page 4. Students finish the last part of their sheet.")],
 short="Skip the video and the sort. Read the situation, share the finished table from page 3, then go straight to the team meeting.",
 homework="assign Dr. Gabriel Wardi’s episode (32 minutes). He studied engineering before he became an emergency doctor.",
 video=("VB8JRA4FoAQ", 374),
 answers=table(["Card", "AI score", "Sepsis?", "Why"], [[i, c[3], "<strong>Yes</strong>" if c[4] else "No", c[5]] for i, c in enumerate(CARDS, 1)], "key") +
  '<h3>The finished table</h3>' + table(["Alarm rings at", "Alarms", "Sick patients caught", "False alarms", "Missed"], [[f"{l} or higher", *at(l)] for l in (40, 60, 80)]) +
  '''<h3>What it shows</h3><ul><li>There is no perfect line. A low line catches everyone but rings nine times for four sick patients. A high line is quiet but misses three.</li>
  <li>All three choices can be defended. Look for a reason that names who is helped and who is put at risk.</li>
  <li>Many groups will find some patients the AI ranks low, or miss some it ranks high. That is the point: use both.</li></ul>''',
 groups=["hospital leader, doctor, nurse and data scientist. The leader also keeps time.", "add the family member.", "add the safety officer."],
 pair="one person argues for the lowest line and one for the highest. Then agree on a line and one rule together.",
 talk=[("Which mistake is worse here: a missed case or a false alarm? When would your answer change?", "a missed case can cost a life; too many false alarms can make people stop listening."),
  ("Patient 6 had a low score. Who noticed the problem, and how could the hospital make sure that clue is heard?", "his daughter; ask families, and let nurses raise an alarm themselves."),
  ("The AI says sick, and the doctor says fine. What should happen next?", "check again, run a test or ask another person, instead of just picking a winner."),
  ("Should patients be told that an AI is watching their numbers?", "respect and trust, and also what a worried patient would do with that news.")],
 real=f'''<p>The hospital, the patients, the scores and the numbers on the role cards are made up. This is a class activity, not medical advice. Sepsis is real: it is the body’s extreme response to an infection, and it is an emergency ({a("https://www.cdc.gov/sepsis/about/index.html", "CDC: about sepsis")}).</p>
<ul><li>Dr. Wardi’s team put a real sepsis AI into two emergency departments. Deaths from sepsis in the hospital fell by 17%, or 1.9 percentage points. The study compared before and after, so it can’t prove that the AI was the only cause ({a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10805720/", "read the study")}).</li>
<li>When alarms ring too often, health workers can start to ignore them. It’s called {a("https://psnet.ahrq.gov/primer/alert-fatigue", "alert fatigue")}.</li></ul>''',
 case_title="The situation: one alarm, twelve patients",
 case=lead('''<h3>Where you are</h3><p>You work at Fernhollow Hospital. It’s a busy night in the emergency department, with 12 patients waiting.</p>
<p>Some of them could be getting <strong>sepsis</strong>. That is when the body’s response to an infection starts to harm the body itself. It moves fast, it’s easy to miss, and early treatment saves lives.</p>''') + '''
<h3>The new tool</h3><p>The hospital has an AI that reads each patient’s numbers and gives a score from 0 to 100. A higher score means the AI is more worried. When a score reaches the <strong>alarm line</strong>, an alarm rings and a nurse must go and check.</p>
<h3>Two ways to be wrong</h3>''' + two("A missed case", "The patient is getting sepsis, and no alarm rings.", "A false alarm", "The alarm rings, but the patient doesn’t have sepsis.") + '''
<h3>First, try it yourself</h3><p>You get a card for each patient. The cards don’t show the AI’s score.</p>
<p class="rule">Your nurses can check <strong>four patients</strong> right now. Which four do you choose?</p>
<h3>Then your team decides where the alarm rings</h3>''' + abc(("At 40.", "It rings a lot."), ("At 60.", "It rings sometimes."), ("At 80.", "It rings only when the AI is very worried.")) + '<p class="small">This hospital and its patients are made up. If you or someone you know may have sepsis, get medical help right away.</p>',
 cards=[(f"Patient cards {k+1} to {k+6}", grid([f'<h3>Patient {i}</h3><p class="meta"><strong>Age {c[0]}</strong><br/>Came in for: {c[1].lower() if c[1] != "Flu" else "flu"}</p><p class="msg">{e(c[2])}</p>' for i, c in list(enumerate(CARDS, 1))[k:k+6]])) for k in (0, 6)],
 roles=[
 ("Hospital leader", "You run the meeting and make the final choice.", "Your job", ["Give each person one minute. Then everyone asks questions for two.", "Each alarm takes a nurse about 15 minutes.", "For these 12 patients, that is over two hours of nurse time at line 40, and half an hour at line 80.", "Read out the twist card. Then choose line 40, 60 or 80, add a rule, and say what you’re giving up."],
  "Open with", "“We have a new AI alarm. Tonight we decide when it should ring.”", "Good questions to ask", "“Who gets hurt if we’re wrong?” “What happens after the alarm rings?”",
  "Dr. Natalie Pageler studied engineering, became a children’s doctor, and is now Chief Information Officer at Seattle Children’s."),
 ("Emergency doctor", "You worry most about missing someone who is sick.", "What you know", ["With sepsis, every hour matters.", "At line 80, the alarm misses three of the four sick patients.", "The alarm is a reason to look, not an order to treat. Medicine that someone doesn’t need can cause harm.", "A score can’t see a whole person. You can."],
  "Start with", "“I’d rather check someone who’s fine than miss someone who isn’t, because…”", "Be ready for", "“Can you really check nine patients at once?”",
  "Dr. Gabriel Wardi first volunteered in an emergency department, giving people blankets. Now he treats patients and studies AI for sepsis."),
 ("Nurse", "You’re the one who runs when the alarm rings.", "What you know", ["At line 40, the alarm rings nine times, and five are false.", "When most alarms are false, people start to tune them out.", "Every false alarm takes you away from another patient.", "You often spot trouble before any machine does."],
  "Start with", "“If this alarm rings all night, here’s what will happen…”", "Be ready for", "“Which patient are you willing to miss?”",
  "Some nurses also train in computing. They help hospitals choose and design tools like this one. The field is called nursing informatics."),
 ("Data scientist", "You built the AI. You explain what it can and can’t do.", "What you know", ["The score is a warning, not a diagnosis. A patient with 82 had the flu, not sepsis. A patient with 44 did have sepsis.", "It learned from past patients. It may work less well for people it has rarely seen.", "Moving the line doesn’t make the AI smarter. It only trades one kind of mistake for the other.", "Twelve patients is far too few to judge it fairly."],
  "Start with", "“Here’s what the score means, and what it doesn’t…”", "Be ready for", "“Why did your AI give Patient 6 only 44?”",
  "Dr. Mayank Goel is a computer scientist who turns phones, earbuds and watches into health tools. He says he talks more to doctors than to computer scientists."),
 ("Family member", "Patient 6 is your father. You speak for patients and families.", "What you know", ["You told the front desk, “He isn’t himself today.” Nobody typed it into the computer.", "The AI gave him 44. He was very sick.", "You’d want to know that an AI was part of his care.", "You’d want a person to explain what happens next."],
  "Start with", "“You all have numbers. Here’s what I saw…”", "Be ready for", "“Would you have wanted the alarm to ring, even if it was wrong?”",
  "Many hospitals ask patients and families to join advisory groups that help shape how care works."),
 ("Safety officer", "You track mistakes so they don’t happen twice. You also keep time.", "Your job", ["Tell each speaker when they have 10 seconds left.", "Make sure the team counts both kinds of mistakes, not only one.", "Once, you can stop the meeting and ask a question. Someone has to answer it before anyone goes on.", "At the end, tell the class what your team chose."],
  "Start with", "“How will we know if the alarm is really what helped? I’d want to check…”", "Speaking order", "Leader, doctor, nurse, data scientist, family, you (1 minute each). Questions (2). Twist card (2). Leader decides (2).",
  "Dr. Julia Adler-Milstein studies whether people can catch an AI’s rare mistakes. Her first research job was as an entry-level assistant.")],
 sheet1=("Who needs help first?", NAMES + '''<h3>1. Choose four patients</h3><p>Mark the four your group would check first. Your teacher will give you the other two columns.</p>''' + sort_table(["We’d check first", "AI score", "Sepsis?"]) +
  "<h3>2. Test the alarm line</h3><p>We caught ____ of the 4 sick patients. Now count for the AI:</p>" + table(["Alarm rings at", "Alarms", "Caught", "False alarms", "Missed"], [["40 or higher", "", "", "", ""], ["60 or higher", "", "", "", ""], ["80 or higher", "", "", "", ""]], "sort count3") + f'''<h3>3. Look closer</h3><p>Which patient surprised you most, and why?</p>{LINE*2}'''),
 sheet2=("The team meeting", f'''<p><strong>My role:</strong></p>{LINE}<h3>4. Listen for the strongest points</h3>{boxes("For a lower line (more alarms)", "For a higher line (fewer alarms)")}
<h3>5. What our team decided</h3>''' + ticks("A. The alarm rings at 40", "B. The alarm rings at 60", "C. The alarm rings at 80") + "<p>Which rules did you add? Check any you chose.</p>" + ticks("A nurse checks the patient before any treatment starts", "Nurses and families can raise an alarm without the AI", "Patients are told that the hospital uses an AI alarm", "The hospital counts misses and false alarms every month") + f"<p>The reason for our choice:</p>{LINE}<p>What we’re giving up by choosing it:</p>{LINE}" + own("I’d trust an AI with my health if…")))
