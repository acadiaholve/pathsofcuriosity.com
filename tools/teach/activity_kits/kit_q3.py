from kitlib import *
IDEAS = [
 ("Eye level", "Put the most popular books face out by the front door, at eye level. Every other book stays where it was.", "Fair", "Easy to ignore, and it hides nothing. It’s close to Dr. Bhanot’s fruit example."),
 ("Friendly reminder", "Send a text when a book a student asked for is ready: “Your book is here. Pick it up by Friday.”", "Fair", "It helps students do something they already chose. Ask whether they can turn it off."),
 ("Automatic book", "Check out a book to every student each month. Anyone who doesn’t bring it back pays a late fee.", "Crosses the line", "Saying no takes work and can cost money. Ask: would it be fair with no fee?"),
 ("Name and shame", "Hang a list by the office of every student who hasn’t borrowed a book this year.", "Crosses the line", "It embarrasses people, and what you borrow is private. Being shown in last place can also make people give up."),
 ("Everyone’s doing it", "Put up a sign: “Most students here borrowed a book this month.” In fact, only one in three did.", "Crosses the line", "It isn’t true. Ask: what true sentence could the sign use?"),
 ("Class visit", "Every homeroom visits the library once a month. Borrowing a book is up to each student.", "Open to debate", "The visit isn’t a choice, but the borrowing is. Let groups argue it."),
]
KIT = dict(q=3, title="The Nudge Test", series="Data, Behavior & Human Systems", time="45 minutes, or 30 without the video and card sort",
 fits="Economics, psychology, statistics, civics, advisory", need="These pages, scissors, pens and a die per group, or the number cards on page 7.",
 lead="A school asked an AI for ways to get more students to borrow library books. Students decide which ideas are fair, test one with dice, then hold a school meeting to decide what to do with the results.",
 goals=["Tell a fair nudge from one that tricks or pressures people", "Run a simple experiment with two groups and compare them", "Explain why a small test can fool you"],
 case_name="The challenge", card_name="Idea cards and number cards", before="Find one die for each group, and play the video clip once.",
 standards="CCSS ELA SL.9-10.1, SL.11-12.1, SL.9-10.3 and SL.11-12.3 · C3 D2.Eco.1.9-12 and D2.Civ.13.9-12 · ASCA M 6, B-LS 1 and B-LS 7",
 steps=[(3, "Watch", "Play Dr. Syon Bhanot on what a nudge is, and why the fruit is at eye level. Start at 9:02 and stop at 11:43."),
  (3, "Read the challenge", "Read it together. Ask for one nudge students have met today."),
  (7, "Judge the ideas", "Give each group the six idea cards. They sort them into “fair” and “crosses the line,” then write one better idea of their own."),
  (9, "Test it", "Each group picks one fair idea to test. They roll 12 times for each library, usual and nudged, and write down each number. Then read out the secret rule (page 3)."),
  (3, "Add it up", "Put every group’s two totals on the board and add them. Compare the class with each group."),
  (3, "Prepare", "Hand out the role cards. Everyone picks two facts and one question to ask."),
  (11, "Hold the school meeting", "All groups meet at once. In minutes: principal opens (1), the other five speak (1 each), everyone asks questions (1), the principal reads the twist card and the group reacts (2), the principal decides (2)."),
  (6, "Share, talk and write", "Each group says A, B or C with one reason. Use one or two questions from page 4. Students finish their sheet.")],
 short="Skip the video and idea cards. Read the challenge, test “eye level” with dice, add up the class, then meet.",
 homework="assign Dr. Syon Bhanot’s episode (45 minutes). He planned to work in foreign policy, then found economics in graduate school.",
 video=("RGEZPqk_GMA", 542),
 answers=table(["Idea", "Our view", "Why"], [[f"{i}. {c[0]}", c[2], c[3]] for i, c in enumerate(IDEAS, 1)], "key keyw") + '''
<h3>The secret rule for the dice</h3><p>Don’t share this until every group has written down all 24 rolls. Each roll is one student.</p>
<p class="rule"><strong>Usual library:</strong> 1 or 2 means the student borrowed a book.<br/><strong>With the nudge:</strong> 1, 2 or 3 means the student borrowed a book.</p>
<h3>What you’ll see</h3><ul><li>The nudge really works in this game. It moves borrowing from one student in three to one in two, or about 4 in 12 to 6 in 12.</li>
<li>Even so, about <strong>one group in four</strong> will see no improvement, just by luck. Some will see a huge one. Neither is a mistake.</li>
<li>Add the class together and the difference gets clearer. With six groups, the total points the wrong way less than one time in 20.</li>
<li>If your class total still shows nothing, say so. It can happen, and it’s a good reason to choose “test longer.”</li></ul>
<h3>Where the AI went wrong</h3><p>The AI was told to raise one number: books borrowed. It wasn’t told to be fair or honest, so some of its ideas weren’t. Ask students what they would have typed instead.</p>''',
 groups=["principal, behavioral scientist, data analyst and student representative. The principal also keeps time.", "add the librarian.", "add the fairness reviewer."],
 pair="roll 24 times for each side instead of 12. Then one person argues for using the nudge and one for testing longer.",
 talk=[("What makes a nudge fair? Write a one-sentence rule.", "you can easily say no, it’s honest, and you’d agree it’s good for you."),
  ("Your group and the group next door got different results from the same nudge. Who is right?", "both reported what they saw. Small tests bounce around, so add more students."),
  ("Suppose borrowing goes up after you add a nudge, but you had no second group. What else could explain it?", "exams, a new book, bad weather, or people acting differently because they’re watched."),
  ("Where have you seen a nudge that helps the company more than you?", "a real example, such as autoplay, streaks or a hidden “no thanks” button.")],
 real=f'''<p>The school, the AI’s ideas, the dice rule and the numbers on the role cards are made up. Nudges and experiments like this are real.</p>
<ul><li>Dr. Bhanot runs experiments with governments and cities. In a summer jobs program in Philadelphia, reminders helped more young people finish their applications. In a water-saving contest, telling people they were in last place discouraged them. He explains both in his {a("https://pathsofcuriosity.com/transcripts/syon-bhanot.html", "interview")}.</li>
<li>His test for a nudge: would the person agree that it helps them get what they really want?</li></ul>''',
 case_title="The challenge: get more books off the shelf",
 case=lead('''<h3>What’s going on</h3><p>At one high school, only one student in three borrows a library book each month. The library is good, and it’s free. Most students say they’d like to read more, but they forget or they’re busy.</p>''') + '''
<h3>What a nudge is</h3><p>A <strong>nudge</strong> is a small change to how a choice is set up. It makes one option easier, but you can still say no. Fruit at eye level in the cafeteria is a nudge. Banning chips is not.</p>
<h3>What the school did</h3><p>The principal asked an AI: “How do we get more students to borrow books?” It gave six ideas. Some are fair. Some are not.</p>
<h3>First, judge the ideas</h3><p class="rule">A <strong>fair nudge</strong> is honest, easy to say no to, and helps students do something they’d agree is good for them.</p>
<h3>Next, test one</h3><p>Compare 12 students in the usual library with 12 who get the nudge. You’ll use dice, and your teacher has a secret rule that says who borrowed a book.</p>
<h3>Then your school decides</h3>''' + abc(("Use it.", "Start the nudge for the whole school."), ("Test longer.", "Try it with more students first."), ("Drop it.", "Look for a better idea.")) + '<p class="small">This school and its numbers are made up for this activity.</p>',
 cards=[("Idea cards 1 to 6", grid([f'<h3>{i}. {c[0]}</h3><p class="msg">{e(c[1])}</p>' for i, c in enumerate(IDEAS, 1)])),
  ("Number cards, if you have no dice", '<p class="how">Turn the six cards face down and mix them. Pick one, write down the number, put it back and mix again. Each pick is one roll.</p>' + grid([f'<p class="num" aria-label="Number {i}">{i}</p>' for i in range(1, 7)]))],
 roles=[
 ("Principal", "You run the meeting and make the final choice.", "Your job", ["Give each person one minute. Then everyone asks questions.", "The nudge would cost $300 for the year.", "Parents will ask you two things: does it work, and is it fair?", "Read out the twist card. Then choose A, B or C, and say what you’re giving up."],
  "Open with", "“We tested one idea to get more books borrowed. Should we use it?”", "Good questions to ask", "“Could this just be luck?” “Who does this leave out?”",
  "As a high school class president, Aaron Klein helped win a vote to rebuild his school. He became an economist who works on public policy."),
 ("Behavioral scientist", "You designed the test. You want it done right.", "What you know", ["People don’t always do what they mean to. They forget, and they pick what’s easy.", "You need two groups, chosen by chance, or you can’t tell what caused a change.", "A nudge should help people do what they’d want to do anyway.", "Something that works in one school may not work in the next."],
  "Start with", "“Here’s what we tested, and how we kept it fair…”", "Be ready for", "“Isn’t a nudge just a nice word for a trick?”",
  "Dr. Syon Bhanot does this job. He works with governments and cities to test small changes in real life."),
 ("Data analyst", "You bring the numbers and say how sure we can be.", "What you know", ["Read out your group’s two totals, and the class totals.", "Twelve students in each group is a small test. Luck can hide a real change or make a fake one.", "The more students you test, the more you can trust the answer.", "If the groups next to you got different results, that’s normal."],
  "Start with", "“In our test, ___ of 12 borrowed a book without the nudge, and ___ of 12 with it.”", "Be ready for", "“Just tell us yes or no. Does it work?”",
  "Dr. Berkeley Dietvorst started college in finance. A class he took by chance led him to study how people make predictions."),
 ("Student representative", "You speak for students. It’s your choice that’s being nudged.", "What you know", ["Some students don’t borrow because they work after school or take care of family.", "Nobody likes finding out later that they were part of a test.", "A good nudge is one you’d be fine having explained to you.", "You can still like the idea and ask for changes."],
  "Start with", "“If I were the one being nudged, I’d want to know…”", "Be ready for", "“You can always say no. So what’s the problem?”",
  "Dr. Alex Rosenblat rode more than 5,000 miles with Uber drivers to hear how an app’s choices felt to the people inside it."),
 ("Librarian", "You know the library, the books and the students.", "What you know", ["Borrowed isn’t the same as read. You’ve seen books come back unopened.", "The best nudge you know is asking a student what they like.", "If borrowing doubles, you’ll need more books and more help.", "You keep what students borrow private."],
  "Start with", "“Before we count books, let’s ask what we really want…”", "Be ready for", "“If it gets more books out the door, why not?”",
  "Dr. Kentaro Toyama ran more than 50 technology projects in India. He learned that tools help most when good people are already there."),
 ("Fairness reviewer", "You check that nobody is tricked, shamed or left out. You also keep time.", "Your job", ["Tell each speaker when they have 10 seconds left.", "Ask: Is it honest? Is it easy to say no? Would students agree it’s good for them?", "Once, you can stop the meeting and ask a question. Someone has to answer it before anyone goes on.", "At the end, tell the class what your school chose."],
  "Start with", "“I checked this idea against our three questions…”", "Speaking order", "Principal, scientist, analyst, student, librarian, you (1 minute each). Questions (1). Twist card (2). Principal decides (2).",
  "Universities have review boards that check studies on people before they start. The boards look for risks and make sure people are treated fairly.")],
 sheet1=("Does the nudge work?", NAMES + '''<h3>1. Judge the ideas</h3><p>Write F for fair, X for crosses the line or ? for not sure.</p>''' + table(["Idea 1", "Idea 2", "Idea 3", "Idea 4", "Idea 5", "Idea 6"], [["&nbsp;", "", "", "", "", ""]], "sort six") + f"<p>Our own better idea:</p>{LINE*2}" +
  "<h3>2. Test one idea</h3><p>The idea we’re testing: ______________________________</p><p>Roll once for each student and write the number. Don’t skip or redo any.</p>" + table(["Student"] + [str(i) for i in range(1, 13)], [["Usual"] + [""] * 12, ["Nudge"] + [""] * 12], "sort rolls") +
  "<h3>3. Count, using your teacher’s secret rule</h3>" + table(["", "Usual library", "With the nudge"], [["Our group: borrowed, out of 12", "", ""], ["Whole class: borrowed", "", ""], ["Whole class: students tested", "", ""]], "sort count3") + f"<p>Did your group and the class agree? What might explain it?</p>{LINE*2}"),
 sheet2=("The school meeting", f'''<p><strong>My role:</strong></p>{LINE}<h3>4. Listen for the strongest points</h3>{boxes("For using the nudge now", "For waiting or dropping it")}
<h3>5. What our school decided</h3>''' + ticks("A. Use it for the whole school", "B. Test longer with more students", "C. Drop it and find a better idea") + "<p>What did you add? Check any you chose.</p>" + ticks("Tell students about the nudge and why it’s there", "Make it easy to say no", "Check who isn’t being helped", "Set a date to look at the numbers again") + f"<p>The reason for our choice:</p>{LINE}<p>What we’re giving up by choosing it:</p>{LINE}" + own("The next time an app nudges me, I’ll ask…")))
