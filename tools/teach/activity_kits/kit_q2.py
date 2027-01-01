from kitlib import *
CARDS = [
 ("Jan 8", "Design", "Factory", "Test report: the buckle opened in 3 of 40 pull tests. Can we talk before we order more?", 1, 1, "Clear yes. It shows a problem in testing."),
 ("Jan 9", "Office", "Everyone", "Lunch order goes in at 11. Veggie or turkey?", 0, 0, "Clear no."),
 ("Jan 12", "Factory", "Design", "The new buckle costs 20 cents less per helmet. Samples arrive Friday.", 1, 1, "Yes, but open to debate. It shows a change to the buckle, not a known problem."),
 ("Jan 15", "Driver", "Office", "The seat belt buckle in the delivery van is stuck. Please book a repair.", 0, 1, "The AI’s false alarm. It has the word “buckle,” but it’s about a van."),
 ("Jan 19", "Tester", "Design", "The click thing popped again today. Same as last week.", 1, 0, "The AI missed it. It never says “buckle” or “helmet.”"),
 ("Jan 22", "Marketing", "Design", "Can we borrow a blue helmet for the photo shoot? Blue looks great on camera.", 0, 0, "Clear no. It’s about the helmet, not the buckle."),
 ("Jan 26", "Customer help", "Design", "A shop trying our early samples says the chin strap came undone when a rider shook her head.", 1, 1, "Clear yes. It says “chin strap,” and the AI still caught it."),
 ("Jan 30", "Design", "Manager", "About what we said at lunch: I would still wait. Someone could get hurt.", 1, 0, "The AI missed it. A person might too, because it never says what “it” is. Ask what else you’d want to read."),
 ("Feb 2", "Manager", "Everyone", "The office is closed on Monday. Enjoy the long weekend.", 0, 0, "Clear no."),
 ("Feb 5", "Factory", "Manager", "We can fix the buckle, but it adds two weeks. Should we go ahead?", 1, 1, "Clear yes. It shows a manager was told."),
 ("Feb 9", "Marketing", "Web team", "Please list the helmet in three sizes on the website: S, M and L.", 0, 0, "Clear no."),
 ("Feb 12", "Accounts", "Manager", "The bill for the new bike rack came in. Shall I pay it?", 0, 0, "Clear no."),
]
yes = [i for i, c in enumerate(CARDS, 1) if c[4]]; ai = [i for i, c in enumerate(CARDS, 1) if c[5]]
missed, false = [i for i in yes if i not in ai], [i for i in ai if i not in yes]
assert (len(yes), len(ai), missed, false) == (6, 5, [5, 8], [4])
W = {1: "Hand over", 0: "Leave out"}
KIT = dict(q=2, title="AI in the Courtroom", series="Power, Law & Civic Life", time="45 minutes, or 30 without the video and card sort",
 fits="Civics, law, debate, computer science, advisory",
 lead="A company wants AI to sort two million messages for a court case. The other side says no. Students sort some of the messages by hand, see what the AI got wrong, then hold a hearing and decide.",
 goals=["Measure what a sorting tool finds and what it misses", "Argue one side of a question using evidence", "Write a fair rule for using AI in a decision that matters"],
 case_name="The case", card_name="Message cards", before="Play the video clip once, and check the link works at your school.",
 standards="CCSS ELA SL.9-10.1, SL.11-12.1, SL.9-10.3 and SL.11-12.3 · C3 D2.Civ.12.9-12 and D2.Civ.13.9-12 · ASCA M 6, B-LS 1 and B-LS 7",
 steps=[(5, "Watch", "Play Jennifer Leonard’s story about sorting boxes of paper as a new lawyer. Start at 7:19 and stop at 11:39."),
  (3, "Read the case", "Hand out the case and read it together. Check that everyone can say what the judge has to decide."),
  (8, "Sort", "Give each group the 12 message cards. They make two piles, “hand over” and “leave out,” and mark their choices on the student sheet."),
  (5, "Check the AI", f"Write the AI’s picks on the board: cards {AND(ai)}. Then read out the answers from page 3. Groups count what they found and what the AI found."),
  (3, "Prepare", "Hand out the role cards. Everyone picks two facts to use and one question to ask someone else."),
  (12, "Hold the hearing", "All groups run their hearings at once. In minutes: judge opens (1), the four speakers talk (1 each), clerk reads back the best points (1), everyone asks questions (2), the judge reads the twist card and the group reacts (2), the judge decides (2)."),
  (2, "Share", "Each group says A, B or C and gives one reason. Tally the rulings on the board."),
  (7, "Talk and write", "Use two questions from page 4. Students finish the last part of their sheet.")],
 short="Skip the video and the sort. Read the case, share the AI’s results and the answers, then go straight to the hearing.",
 homework="assign Maura Grossman’s episode (35 minutes). She began using AI to find evidence when her law firm had cases with millions of emails.",
 video=("UF2MQv00REQ", 439),
 answers=table(["Card", "Answer", "The AI", "Why"], [[i, W[c[4]], W[c[5]] + ("" if c[4] == c[5] else " <strong>(wrong)</strong>"), c[6]] for i, c in enumerate(CARDS, 1)], "key") +
  f'''<h3>What the count shows</h3><p>Six messages belong in the “hand over” pile. The AI found four, missed two (cards {AND(missed)}) and picked one by mistake (card {false[0]}).</p>
  <ul><li><strong>Finding</strong> and <strong>picking correctly</strong> are two different scores. A tool that hands over everything misses nothing, but it helps nobody.</li>
  <li>If a group argues well for a different answer, let it stand. Real reviewers disagree too.</li>
  <li>The two messages the AI missed are two of the most important. Ask students why that matters more than the score.</li></ul>''',
 groups=["judge, both lawyers and the technology expert. The judge also keeps time.", "add the document reviewer.", "add the court clerk."],
 pair="one person argues for the AI plan and one against. Then agree on a ruling together.",
 talk=[("The AI missed two of six. Did your group do better? What did each one miss?", "people catch hints and nicknames; people also get tired and disagree."),
  ("The twist card found about 2,000 missed messages. How could a court decide how many misses are too many?", "what a missed message could prove; how many people would miss; what it costs to look again."),
  ("Who should have to show that the AI works: the side that uses it, or the side that objects?", "a reason, not just a side. The company has the tool and the messages, so it knows more."),
  ("Where in your own life would you want a person to check the AI’s work?", "a decision that is hard to undo.")],
 real=f'''<p>The case, the company, the messages, the numbers on the role cards and the AI’s results are made up, so they don’t show how well a real tool works. The question is real.</p>
<ul><li>In 2015 a federal judge in New York wrote that courts will let a company sort its own documents this way if it wants to ({a("https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1:2014cv03042/426347/207","Rio Tinto v. Vale")}). In 2016 the same judge refused to force a city to use it ({a("https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1:2010cv03119/361399/97","Hyles v. New York City")}).</li>
<li>A 2011 study by our guest Maura Grossman and Gordon Cormack found that people working with this kind of tool {a("https://scholarship.richmond.edu/jolt/vol17/iss3/5/","could do better than people reading everything")}.</li></ul>''',
 case_title="The case: Lane v. Larkfinch Helmets",
 case=lead('''<h3>What happened</h3><p>Jordan Lane bought a new bike helmet from Larkfinch Helmets. A month later Jordan fell, the chin buckle popped open and the helmet came off. Jordan was hurt.</p>
<p>Jordan says Larkfinch knew the buckle could pop open and sold the helmet anyway. Larkfinch says it didn’t know.</p>''') + '''
<h3>The problem</h3><p>In a court case, each side has to share what it has that matters to the case. Lawyers call this step discovery. Larkfinch has <strong>two million messages</strong> from its workers. Somewhere in there could be proof of what it knew.</p>
<h3>The argument</h3>''' + two("Larkfinch says", "Let AI sort the messages. Reading them all would take ten people a year.", "Jordan’s side says", "The AI could miss the one message that proves the case, and we’d never know.") + '''
<h3>First, try it yourself</h3><p>Your group gets 12 of the messages. Sort them into two piles using this rule:</p>
<p class="rule"><strong>Hand over</strong> any message that helps show what Larkfinch knew about the helmet’s buckle. <strong>Leave out</strong> the rest.</p>
<h3>Then the judge decides</h3>''' + abc(("Yes.", "Larkfinch may use the AI as planned."), ("Yes, with rules.", "Larkfinch may use the AI, and the judge says how it must be checked."), ("No.", "People must read the messages.")) + '<p class="small">This case, the company and the messages are made up for this activity.</p>',
 cards=[(f"Message cards {k+1} to {k+6}", grid([f'<h3>Card {i}</h3><p class="meta"><strong>{c[0]}</strong><br/>From: {c[1]}<br/>To: {c[2]}</p><p class="msg">{e(c[3])}</p>' for i, c in list(enumerate(CARDS, 1))[k:k+6]])) for k in (0, 6)],
 roles=[
 ("Judge", "You decide. You don’t take a side.", "Your job", ["Give each speaker one minute. Then everyone asks questions for two.", "Both sides need to see the messages that matter.", "No search is perfect, by people or by AI. The plan has to be reasonable, not perfect.", "Read out the twist card. Then choose ruling A, B or C, and say what you’re giving up."],
  "Open with", "“This is the hearing in Lane v. Larkfinch Helmets. May Larkfinch use AI to sort its messages?”", "Good questions to ask", "“How would we find out what the AI missed?” “What would it take for people to do this instead?”",
  "Maura Grossman was a psychologist, then a lawyer. She told us that if she started over, she probably would have become a judge."),
 ("Larkfinch’s lawyer", "You want the judge to allow the AI plan.", "What you know", ["Reading all two million messages by hand, at 100 an hour, takes 20,000 hours. That is ten people working full time for a year.", "The AI could sort them in about a week.", "People will still read every message the AI picks.", "People miss things too. Did your group find all six?"],
  "Start with", "“Your Honor, we want to use AI because…”", "Be ready for", "“What about the important messages the AI missed?”",
  "As a new lawyer, Jennifer Leonard worked on the defense side of lawsuits. She now helps law firms and courts work out how to use AI."),
 ("Jordan Lane’s lawyer", "You want the judge to say no, or to set strong rules.", "What you know", ["In the test, the AI missed two of the six messages that mattered.", "One of them said the “click thing” popped again. It never used the word “buckle.”", "Larkfinch chose the AI, and Larkfinch ran the test.", "If a message is left out, your side may never know it exists."],
  "Start with", "“Your Honor, this plan isn’t fair to Jordan because…”", "Be ready for", "“People miss messages too. Why is the AI worse?”",
  "Clarence Okoh is a civil rights attorney. He fights harmful uses of AI in schools, courts and hiring."),
 ("Technology expert", "You explain how the AI works. You don’t take a side.", "What you know", ["The AI learned from messages that people had already sorted. If they sorted badly, it learned badly.", "Twelve messages is a tiny test. A real one needs many more.", "One good check: pick a few thousand messages at random from the “leave out” pile and have people read them.", "You can set the AI to catch more, but then people have more to read."],
  "Start with", "“Your Honor, here is what this AI can and can’t do.”", "Be ready for", "“Can you promise it will find everything?”",
  "Courts sometimes call in a neutral expert, called a special master. Maura Grossman has done that job."),
 ("Document reviewer", "You’re a lawyer who has sorted messages by hand. You tell the court what it’s like.", "What you know", ["You can catch a nickname, a joke or a hint.", "After hours of reading you get tired, and you miss things.", "Two careful people can sort the same message in different ways.", "It takes patience, and it’s one way new lawyers get to know a case."],
  "Start with", "“Your Honor, when a person reads these messages…”", "Be ready for", "“Did every group in this room sort the cards the same way?”",
  "Jennifer Leonard did this job in 2006. She expects a new one: AI auditors, who check what AI produces, “almost like fact-checkers.”"),
 ("Court clerk", "You keep the hearing moving and write down what happens.", "Your job", ["Call each speaker, and say when they have 10 seconds left.", "Write down each side’s best point. Read both out after the last speaker.", "Once, you can stop the meeting and ask a question. Someone has to answer it before anyone goes on.", "At the end, tell the class what your judge decided and why."],
  "Speaking order", "Judge, both lawyers, expert, reviewer, you (1 minute each). Questions (2). Twist card (2). Judge decides (2).", "Remember", "Let people finish their sentence.",
  "Nathan Wessler spent a year as a law clerk, a different job, helping a judge research and write decisions.")],
 sheet1=("Can you beat the AI?", NAMES + '''<h3>1. Sort the messages</h3><p>Write H for hand over or L for leave out. Fill in your group’s column first. Your teacher will give you the other two.</p>''' + sort_table(["Our group", "The AI", "Answer"]) +
  "<h3>2. Count</h3>" + table(["", "Us", "The AI"], [["Found, out of 6", "", ""], ["Missed", "", ""], ["Picked by mistake", "", ""]], "sort count3") + f'''<h3>3. Look closer</h3><p>Pick one message the AI got wrong. Why do you think it was hard for the AI?</p>{LINE*2}'''),
 sheet2=("The hearing", f'''<p><strong>My role:</strong></p>{LINE}<h3>4. Listen for the strongest points</h3>{boxes("For using the AI", "Against using the AI")}
<h3>5. The ruling in our hearing</h3>''' + ticks("A. Yes, as planned", "B. Yes, with rules", "C. No, people must read the messages") + "<p>If you chose B, which rules? Check any you want.</p>" + ticks("People read every message the AI picks", "People check a random sample of the “leave out” pile", "Larkfinch explains how the AI was trained and tested", "Jordan’s side helps choose the test messages") + f"<p>The reason for the ruling:</p>{LINE}<p>What we’re giving up by choosing it:</p>{LINE}" + own("If a computer helps make a decision about me, I want to know…")))
