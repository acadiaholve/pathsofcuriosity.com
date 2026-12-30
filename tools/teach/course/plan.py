"""The semester course: what happens in every class. Lessons are named by guest slug and filled in from tools/teach/lessons.
build.py makes the handouts from this and tools/guest-pages/course.py makes the web page."""

TITLE = "Careers in an AI World"
SUB = "A one-semester elective built on 24 interviews"
BIG = "How is AI changing the work people do, and what kind of work do you want to do?"

GOALS = ["Explain how AI is used in several fields, what it does well and where it goes wrong.",
         "Make a case in one paragraph: a clear claim, evidence and a fair answer to the other side.",
         "Read the numbers behind a claim and say what they can't show.",
         "Compare real jobs by the work, the training and the pay, and plan a next step.",
         "Interview an adult about their work and turn it into something other people want to hear."]

# Classes: ("lesson", slug) · ("careers", unit) · ("kit", unit) · ("plan"|"make"|"share", unit) · ("check", unit) · ("start"|"end", 1-3)
# extra: the two extra days for a class that meets five days a week
WEEKS = [
 dict(unit=0, classes=[("start", 1), ("start", 2), ("start", 3)],
  home="Listen to all of any interview with the Listening Sheet.",
  extra=["**Topic finder.** Each student picks one question at pathsofcuriosity.com/topic-finder.html and reads what the guests said. Who would disagree with whom?",
         "**Listen together.** Use the full-episode plan at pathsofcuriosity.com/teach-this.html#plan. Mayank Goel's episode fits in one class."]),
 dict(unit=1, classes=[("lesson", "christopher-longhurst"), ("lesson", "julia-adler-milstein"), ("careers", 1)],
  home="Hear one of this week's interviews in full.",
  extra=["**Go deeper.** Do the extra page for the first lesson, on a real test of AI notes. Then use one discussion question you skipped.",
         "**Take the test home.** Students make their own 60-second test (question 6 on the second worksheet's extra page), swap and compare results."]),
 dict(unit=1, classes=[("lesson", "gabriel-wardi"), ("lesson", "natalie-pageler"), ("kit", 1)],
  home="Hear one of this week's interviews in full.",
  extra=["**Go deeper.** Do the extra page for either lesson. Both ask whether the numbers are good enough to trust.",
         "**Twist round.** Play the kit's team meeting again. Everyone takes a new role and each group draws a different twist card."]),
 dict(unit=1, classes=[("lesson", "erin-holve"), ("lesson", "mayank-goel"), ("plan", 1)],
  home="Find the outside source for your project.",
  extra=["**Go deeper.** Do the extra page for the first lesson, on cleaning messy data, or the second, on designing a tool for one person.",
         "**Research day.** Groups find and check their outside source. Ask each group who made it and why they should believe it."]),
 dict(unit=1, classes=[("make", 1), ("share", 1), ("check", 1)],
  home="Your Episode, step 1: choose a job and a person.",
  extra=["**More making time.** Groups finish the label and practice reading it to someone who hasn't seen it.",
         "**Catch up.** Finish missing work, or hear the series recap at pathsofcuriosity.com/episodes.html and note one thing the class left out."]),
 dict(unit=2, classes=[("lesson", "nathan-wessler"), ("lesson", "veena-dubal"), ("careers", 2)],
  home="Hear one of this week's interviews in full.",
  extra=["**Go deeper.** Do the extra page for the second lesson, which sets three views of one app side by side. Which source is strongest, and why?",
         "**Fact or opinion?** Students mark up one page of either guest's transcript. What could you check, and what is the guest's own view?"]),
 dict(unit=2, classes=[("lesson", "maura-grossman"), ("lesson", "jennifer-leonard"), ("kit", 2)],
  home="Hear one of this week's interviews in full.",
  extra=["**Go deeper.** Do the extra page for the first lesson, \"Does this photo add up?\"",
         "**Second hearing.** Run the kit's hearing again with new roles. Groups that ruled for AI must now argue against it."]),
 dict(unit=2, classes=[("lesson", "ramesh-srinivasan"), ("lesson", "clarence-okoh"), ("plan", 2)],
  home="Find a real rule, from a school, company or government, that is like yours.",
  extra=["**Go deeper.** Do the extra page for either lesson. One shows how a small difference grows, and the other fixes a hiring rule.",
         "**Find a real rule.** Groups read the real rule they found. What did its writers think of that you didn't?"]),
 dict(unit=2, classes=[("make", 2), ("share", 2), ("check", 2)],
  home="Your Episode, step 2: ask your person and write your questions.",
  extra=["**Practice interview.** Pairs interview each other with their real questions, then cut any question that gets a one-word answer.",
         "**Catch up.** Finish missing work, or hear the series recap and note one thing the class left out."]),
 dict(unit=3, classes=[("lesson", "syon-bhanot"), ("lesson", "alex-rosenblat"), ("kit", 3)],
  home="Hear one of this week's interviews in full.",
  extra=["**Go deeper.** Do the extra page for the first lesson, on cutting a long form, or the second, on checking a real choice.",
         "**Bigger test.** Each group rolls the kit's dice test three more times. Does the answer get clearer when you add the results together?"]),
 dict(unit=3, classes=[("lesson", "aaron-klein"), ("lesson", "berkeley-dietvorst"), ("careers", 3)],
  home="Hear one of this week's interviews in full.",
  extra=["**Go deeper.** Do the extra page for the second lesson, \"Can you beat 70%?\" It needs paper slips and a bag.",
         "**Interview time.** Students prepare for or write up their interviews. Meet with anyone who has no one to interview yet."]),
 dict(unit=3, classes=[("lesson", "jathan-sadowski"), ("lesson", "kentaro-toyama"), ("plan", 3)],
  home="Collect the data for your project.",
  extra=["**Go deeper.** Do the extra page for the first lesson. It uses a real witness statement from 1812.",
         "**Test your test.** Two students count the same thing without talking. If they get different numbers, the rule for counting needs work."]),
 dict(unit=3, classes=[("make", 3), ("share", 3), ("check", 3)],
  home="Your Episode, step 3: do the interview.",
  extra=["**More making time.** Groups fix their graph after someone from another group tries to read it.",
         "**Catch up.** Finish missing work, or hear the series recap and note one thing the class left out."]),
 dict(unit=4, classes=[("lesson", "daniel-whiteson"), ("lesson", "michael-zevin"), ("kit", 4)],
  home="Hear one of this week's interviews in full.",
  extra=["**Go deeper.** Do the extra page for either lesson. Both use real physics results.",
         "**Real glitches.** Look through real detector pictures at Gravity Spy, a free volunteer project (zooniverse.org). Show it on your screen, so no student has to sign up."]),
 dict(unit=4, classes=[("lesson", "brian-oshea"), ("lesson", "artemis-spyrou"), ("careers", 4)],
  home="Your Episode, step 4: choose your best parts and put them in order.",
  extra=["**Go deeper.** Do the extra page for the first lesson and grow a galaxy on paper.",
         "**Episode workshop.** Students read their plan to a partner, who says where they would stop listening."]),
 dict(unit=4, classes=[("lesson", "noah-kurinsky"), ("lesson", "shohini-ghose"), ("plan", 4)],
  home="Trace your claim back to where it started.",
  extra=["**Go deeper.** Do the extra page for the second lesson, on the butterfly effect. It needs a calculator.",
         "**Source hunt.** Groups follow their headline back to the scientists' own words. Ask for help from the library if you can."]),
 dict(unit=4, classes=[("make", 4), ("share", 4), ("check", 4)],
  home="Your Episode, step 5: finish it.",
  extra=["**Episode workshop.** Recording, editing and reading aloud. Set up one quiet corner.",
         "**Last fixes.** Partners check each other's episode against the scoring guide before it is due."]),
 dict(unit=0, classes=[("end", 1), ("end", 2), ("end", 3)], home="Nothing new.",
  extra=["**Longer sharing.** Spread the episodes over one more class so nobody is rushed.",
         "**Invite someone.** Ask families or another class to hear a few episodes, if the students agree."]),
]

UNITS = {
 1: dict(ask="When should a person overrule an AI in health care?",
         note="Two guests in this unit are the hosts' aunt and uncle, Erin Holve and Chris Longhurst. We say so on the site and in their lessons."),
 2: dict(ask="Which decisions about people should never be left to a computer alone?",
         note="Several guests in this unit argue for a point of view. Students may disagree with them. The scoring guides reward reasons and evidence, not the side a student takes."),
 3: dict(ask="When a system treats people unfairly, is the problem the tool, the people using it or the rules around it?",
         note="Money and family can be private. Students never have to share their own."),
 4: dict(ask="How sure do you need to be before you tell the world?",
         note="You don't have to know any quantum physics, and neither do your students."),
}

KITS = {1: ("The Trust Question", "Students saw this video clip in the Gabriel Wardi lesson. Skip it and use the 6 minutes for a longer team meeting."),
        2: ("AI in the Courtroom", "Most of this video clip is in the Jennifer Leonard lesson. Skip it and use the 5 minutes for a longer hearing."),
        3: ("The Nudge Test", "Bring one die for each group."),
        4: ("Signal or Noise?", "The clip here is new, so play it.")}

# The careers class: focus for each unit and jobs to open in the career library
CAREERS = {
 1: ("How do people get in?", "Look for the usual training and for other ways in.", ["registered-nurse", "respiratory-therapist", "medical-scribe", "health-informatics-specialist", "biomedical-engineer", "emergency-physician"]),
 2: ("What does a normal day look like?", "Look for the part of the day AI could do, and the part it couldn't.", ["community-organizer", "journalist", "policy-analyst", "ai-auditor", "judicial-law-clerk", "lawyer"]),
 3: ("Pay and training: a fair trade?", "Compare typical pay with the years of training. Pay near you can be different.", ["bank-loan-officer", "rideshare-driver", "research-assistant", "financial-analyst", "economist", "high-school-teacher"]),
 4: ("What could you do this year?", "Write a step you could take in the next month and one for the next year.", ["electrician", "machinist", "software-developer", "electrical-engineer", "podcast-producer", "physicist"]),
}

# Minute plans for the classes that aren't lessons or kits: (50-minute, 45-minute, what to do)
STEPS = {
 "start1": ("What will work look like?", "Notebook page 1. A way to open the career library, or six job pages printed.", [
   (6, 6, "**Write.** Students answer the three questions on notebook page 1. Keep these pages. You'll need them in the last week."),
   (8, 7, "**List.** Pairs list every job they came across today, from the bus driver to whoever made breakfast. For each one, name one thing AI could do and one thing it couldn't."),
   (16, 14, "**Look.** Each student opens one job at pathsofcuriosity.com/careers.html and finds what the day is like, the training and the pay."),
   (10, 9, "**Trade.** Students stand up and tell three people about their job. The listener asks one question."),
   (8, 7, "**Look ahead.** Read the syllabus together. Point out Your Episode, because students need time to find someone to interview."),
   (2, 2, "**Leave with.** One job someone else described that sounded better than expected.")]),
 "start2": ("How do you listen like an interviewer?", "The Berkeley Dietvorst episode, from 12:53 to 16:50. Listening Sheet.", [
   (6, 5, "**Ask.** \"An AI says you have a 5% chance of getting into your dream school. Would you apply?\" Vote yes or no."),
   (6, 6, "**Play it once.** Students only listen. The clip is about 4 minutes. Stop at 16:50, before the talk turns to courts and jail."),
   (6, 6, "**Play it again.** Now they write down one thing he claims, one example he gives and one question they would ask him."),
   (12, 11, "**Talk.** What is the difference between a prediction and a decision? Vote again. Who changed their mind, and which example did it?"),
   (14, 12, "**Look at the questions.** Read Acadia's question in the transcript. She gives Dr. Dietvorst a situation to respond to. Pairs turn three dull questions into better ones: \"Do you like your job?\" \"Is AI good?\" \"Was school hard?\""),
   (6, 5, "**Leave with.** One question they would ask any person about their work. Save it for Your Episode.")]),
 "start3": ("How do you make a case?", "\"How to make your case\" and the two sample paragraphs from the student pack.", [
   (5, 5, "**Remember.** What did Dr. Dietvorst say a prediction can't tell you?"),
   (10, 9, "**Read.** Go through \"How to make your case\" together. Every lesson ends with a paragraph like this."),
   (13, 12, "**Score.** Pairs score sample A and sample B, then compare with another pair. Your notes are under \"The two samples\" below."),
   (15, 13, "**Write.** \"Should a student listen to an AI that says not to apply to their dream school?\" Don't grade this one."),
   (7, 6, "**Fix.** Partners underline the claim, circle the evidence and put a star by the answer to the other side. Whatever is missing gets added.")]),
 "careers": ("Careers class", "The Spark quiz and career map for the unit, from pathsofcuriosity.com/teach-this. A notebook page. One Path Finder for each student.", [
   (8, 7, "**Quiz.** Students take the unit's Spark quiz. It starts a conversation and isn't a tested career assessment."),
   (8, 7, "**Path.** Each student reads one guest's Path Finder and tells a partner which turn surprised them."),
   (16, 14, "**Two jobs.** Students open two jobs in the career library and fill in the notebook table. One must be a job that doesn't always need a four-year degree."),
   (12, 11, "**Compare.** Groups of four put their eight jobs in order, using this unit's question. There is no right order. They have to agree on a reason."),
   (6, 6, "**Next step.** Finish the notebook page.")]),
 "plan": ("Start the project", "The project page and planner from the student pack.", [
   (8, 7, "**Read.** Read the project page and the scoring guide together. Ask students to explain the task back to you."),
   (7, 6, "**Choose.** Groups of three pick from the list. Students can work alone if you agree."),
   (25, 23, "**Plan.** Groups fill in the planner. Visit each group once and ask, \"How will you know?\""),
   (7, 6, "**Trade.** Two groups swap planners. Each writes one question the plan doesn't answer yet."),
   (3, 3, "**Jobs.** Everyone writes down what they will bring to the next project class.")]),
 "make": ("Make it", "What the groups collected at home. Paper, pens or a computer.", [
   (5, 5, "**Check in.** Each group says what is done and what is stuck."),
   (32, 28, "**Make.** Groups build the page. After 15 minutes, ask them to stop and find the weakest part."),
   (8, 7, "**Test.** Someone from another group reads it without any help and says what they think it means."),
   (5, 5, "**Fix.** Change the one thing that confused the reader most.")]),
 "check": ("Unit check", "The unit question. Students can use every worksheet and note from the unit.", [
   (8, 7, "**Get ready.** Students choose two guests from the unit and find one detail from each."),
   (22, 20, "**Write.** Students answer the unit question in one or two paragraphs. Score it like a lesson paragraph, but the evidence must come from two guests."),
   (12, 11, "**Talk.** Hear three different answers. Who changed their mind during the unit?"),
   (8, 7, "**Your Episode.** Read the next step together. Talk to anyone who is behind.")]),
 "end1": ("Listening party, part 1", "Finished episodes. One device with sound for each group. Listener cards.", [
   (5, 5, "**Set up.** Groups of six. Three share today and three share next class. Remind everyone that these are other people's stories, so they stay in the room."),
   (33, 30, "**Share.** Each student gets 10 or 11 minutes: play or read it, then answer questions. Listeners fill in a card for each one."),
   (12, 10, "**Notice.** Which job turned out different from what you expected? Hand the cards to the presenters.")]),
 "end2": ("Listening party, part 2", "The same as last class.", [
   (3, 3, "**Set up.** Same groups."),
   (33, 30, "**Share.** The other three students share."),
   (14, 12, "**Add it up.** As a class, make two lists from every episode: what AI is changing, and what people still do. Compare them with what the 24 guests said.")]),
 "end3": ("Look back and look ahead", "Notebook page 1 from week 1. The last notebook page.", [
   (12, 11, "**Write.** Students answer the week 1 questions again without looking. Then hand back the first page."),
   (10, 9, "**Compare.** What changed? What didn't? Tell a partner."),
   (15, 13, "**Plan.** Finish the last notebook page with one step for this month and one for this year. Name someone who could help."),
   (8, 7, "**Thank.** Write a thank-you note to the person you interviewed."),
   (5, 5, "**Say how it went.** What should stay in this course, and what should go?")]),
}
# How each project is shared (class 2 of its last week)
SHARE = {
 1: ("Read the labels", [(5, 5, "**Hang.** Put the labels on the wall. Each student takes three sticky notes or slips of paper."),
      (25, 22, "**Read.** Students read at least four labels. At each one, they write the question a worried patient would ask."),
      (10, 9, "**Answer.** Groups read their questions and answer the hardest one out loud."),
      (10, 9, "**Write.** On their own: would you say yes to this tool for someone you love? This is a scored paragraph.")]),
 2: ("Hold a public hearing", [(3, 3, "**Set up.** You run the clock. Everyone else is the public."),
      (32, 28, "**Hear.** Each group reads its rule in one minute and takes questions for two or three. Other groups write one comment on every rule: who might it hurt, or what did it miss?"),
      (5, 5, "**Read the comments.** Groups pick the two strongest. They answer them in writing and may change the rule."),
      (10, 9, "**Write.** On their own: what is the best argument against your rule, and does it hold up? This is a scored paragraph.")]),
 3: ("Show your numbers", [(4, 4, "**Set up.** Pair up the groups. One presents while the other asks questions."),
      (24, 22, "**Present.** Each group gets half the time to show its graph. The listeners ask, \"What else could explain that?\""),
      (10, 9, "**Fix.** Groups add one sentence to the report about what they can't be sure of."),
      (12, 10, "**Write.** On their own: what do your numbers not show? This is a scored paragraph.")]),
 4: ("Line up the claims", [(4, 4, "**Set up.** Draw a line across the board from 1, \"just an idea,\" to 5, \"checked many times.\""),
      (26, 23, "**Place.** Each group puts its headline on the line and has two minutes to say why. The class can argue to move it."),
      (8, 7, "**Look.** What do the claims at 5 have that the claims at 1 don't?"),
      (12, 11, "**Write.** On their own: rewrite your headline so it is fair, and explain what you changed. This is a scored paragraph.")]),
}

PROJECTS = {
 1: dict(name="The AI label", one="Make a one-page label that tells patients what an AI health tool does and what can go wrong.",
   why="Food has a label. An AI that helps decide your care usually doesn't. Your group will write one that a worried patient could read in two minutes.",
   pick_h="Pick one tool from the interviews", pick=["An AI that takes notes for the doctor (Dr. Longhurst)", "A second AI that checks the first one (Dr. Adler-Milstein)", "An alarm for sepsis (Dr. Wardi)", "A prediction about who will miss a visit (Dr. Pageler)", "Earbuds that notice how you move (Dr. Goel)"],
   parts=["**What it does,** in one sentence with no jargon", "**What it knows about you,** and where that comes from", "**Two ways it can be wrong,** and who gets hurt each time", "**Who checks it,** and what they can do if they disagree", "**How we would know it works.** Describe a fair test", "**Three questions to ask** before you say yes"],
   need="Use at least two guests and one source from outside the podcast. Say where each fact came from.",
   plan=[("Our tool, and the problem it solves", 2), ("Two guests we will use, and what they said", 3), ("The two mistakes. Which one is worse, and for whom?", 3), ("Our outside source. Who made it, and why do we believe it?", 2), ("Who will do what", 2)],
   rub=[("Explains it", "A patient could say what the tool does after one reading", "Mostly clear, with some jargon", "Hard to follow"), ("Shows the risks", "Gives two different mistakes and who each one hurts", "Gives two mistakes but not who is hurt", "Gives one or none")]),
 2: dict(name="Write the rule", one="Write a one-page rule for one use of AI, defend it at a hearing and improve it.",
   why="Several guests in this unit argue about the rules for AI. Writing a rule that is fair, and that people can follow, is harder than it looks.",
   pick_h="Pick one use of AI", pick=["A school that wants to track where student phones are", "Software that screens applications for a summer job", "An app that offers workers different pay for the same task", "AI that settles small arguments, such as a lost deposit", "The feed in an app that everyone at school uses"],
   parts=["**The problem,** with one real or likely example", "**Who the rule covers**", "**The rule,** in five sentences or fewer", "**How to object.** What can a person do if the decision is wrong?", "**What happens** if someone breaks the rule", "**What it costs.** Every rule makes something harder. Say what"],
   need="Use at least two guests and one real rule that already exists somewhere. Say what you borrowed from it and what you changed.",
   plan=[("Our use of AI, and who could be hurt by it", 2), ("Two guests we will use, and what they said", 3), ("A real rule like ours, and where we found it", 2), ("Someone who would hate this rule, and why", 3), ("Who will do what", 2)],
   rub=[("Works as a rule", "Short, clear and possible to follow and to check", "Clear, but hard to check", "Too vague to follow"), ("Listens", "Answers two comments and changes the rule or explains why not", "Answers one comment", "Doesn't answer comments")]),
 3: dict(name="Count it yourself", one="Collect a small set of numbers, make one graph and say what it can and can't show.",
   why="Some of the guests in this unit learn about people by counting things with care. Now you do it. A small, honest study beats a big, sloppy one.",
   pick_h="Pick one question", pick=["**Yes and no.** Choose five apps or websites. How many steps does it take to join, and how many to leave? Use their help pages, so you don't have to sign up", "**You or the app?** Choose five cities. Guess tomorrow's high temperature in each, then write down what a weather app says. The day after, find out who was closer", "**Already on.** Open the settings of a few apps you have. How many choices were made for you, and who do they help?"],
   parts=["**Your question**", "**How you counted.** Write it so someone else could do it the same way", "**Your numbers,** in a table", "**One graph** with labels", "**What you found,** in two sentences", "**What could be wrong** with your numbers"],
   need="Count things, not people. Don't write down anyone's name, account or private information. Use at least one guest to explain why your question matters.",
   plan=[("Our question, and what we think we will find", 2), ("What we will count, and the exact rule for counting it", 3), ("Our table. Draw it empty", 4), ("Which guest helps explain why this matters?", 2), ("Who will do what, and by when", 2)],
   rub=[("Counts with care", "Someone else could repeat it and get the same kind of numbers", "Most steps are clear", "The method is missing"), ("Stays honest", "Says what the numbers can't show, with a reason", "Names a limit but doesn't explain it", "Claims more than the numbers show")]),
 4: dict(name="How sure are we?", one="Trace a science headline back to its source and rate how sure we should be.",
   why="Good scientists work hard to find their own mistakes. A headline rarely shows how much checking was done. Your group will.",
   pick_h="Pick a claim", pick=["A discovery in space or physics", "Something AI did in science", "Something you saw online and weren't sure about", "Good places to look: news pages from NASA, CERN, a university or a science magazine. Your teacher may have a list"],
   parts=["**The headline,** and where you found it", "**The trail,** from the headline back to the people who did the work", "**The evidence.** What did they measure or build?", "**Who checked it?** Has another team looked?", "**How sure are we?** Rate it from 1, \"just an idea,\" to 5, \"checked many times\"", "**What would change your mind,** up or down"],
   need="Use at least two sources, one of them from the people who did the work. Use one guest's way of checking and say whose it is.",
   plan=[("The headline, and where we found it", 2), ("Where the story came from first", 2), ("What they measured, and who else has checked", 3), ("Which guest's way of checking will we use?", 2), ("Our first rating, and why", 2), ("Who will do what", 2)],
   rub=[("Follows the trail", "Gets back to the people who did the work", "Stops at a news story", "Uses only the headline"), ("Rates it fairly", "The rating fits the evidence and says what would change it", "The rating has a reason", "The rating has no reason")]),
}
SHARED_RUB = [("Uses evidence", "Uses every source the project asks for and says where each fact came from", "One source is missing or unclear", "No sources"),
              ("Easy to read", "A stranger could understand it without help", "Clear in most places", "Confusing or unfinished")]

EPISODE_STEPS = [("Week 5", "Choose", "Pick a job you're curious about and an adult who does it, or something close. Get your teacher's OK."),
                 ("Week 9", "Ask", "Invite them with the message under \"Ask your person\". Write eight questions and show them to your teacher."),
                 ("Week 13", "Interview", "Do the interview. Take notes, even if you record. Say thank you."),
                 ("Week 15", "Plan", "Choose the best three or four parts and put them in order."),
                 ("Week 17", "Finish", "Make your final version and check it against the scoring guide."),
                 ("Week 18", "Share", "Play it or read it to your group and answer questions.")]
EPISODE_RUB = [("Good questions", "Questions lead to stories and follow up on answers", "Mostly good questions", "Yes or no questions"),
               ("The path", "Shows how the person got there, including a turn that surprised them, or something hard and what they did next", "Says how they got there", "Leaves it out"),
               ("AI and the job", "Says what AI is changing in this job and what still takes a person, or why it isn't changing", "Covers only one side", "Leaves it out"),
               ("True to the person", "Quotes are exact, and facts were checked", "A small mistake", "Changes what the person said"),
               ("Worth hearing", "Grabs you early and keeps moving", "Interesting in places", "Hard to follow")]

SAMPLES = [("Sample A", "I think you should apply because it's your dream and you shouldn't let a computer tell you what to do. AI is wrong a lot. Dr. Dietvorst talked about this. Everybody should follow their dreams."),
           ("Sample B", "A student should listen to the AI's number but still make the choice. Dr. Dietvorst says, \"Knowing a prediction doesn't tell us the decision yet.\" He explains that a 20% chance of rain can be a perfect forecast and still not tell you whether to go to the concert. In the same way, a 5% chance doesn't say how much the school means to you or what applying costs. Someone could say that applying is a waste of time if the AI is usually right. That may be true for a student who can't spare the fee, but another student might regret never trying.")]
SAMPLE_NOTES = ["**Sample A: about 5 out of 9.** Claim 3, because it is clear. Evidence 1, because it names Dr. Dietvorst but not what he said. Other side 1. If students give evidence a 2, ask them to point to the detail.",
                "**Sample B: 9 out of 9.** The claim is clear, the evidence is a quote and an example, and it answers a fair objection. Ask students to find the sentence that does the most work."]
PARA = [("Claim", "Says clearly what you think", "Has a view, but it is hard to pin down", "No clear view"),
        ("Evidence", "Uses one detail from the interview and one number or example from class", "Uses only one of the two", "Uses neither"),
        ("Other side", "Names a fair reason someone might disagree and answers it", "Names a reason but doesn't answer it", "Leaves it out")]

GRADES = [("Lesson paragraphs and unit checks", 30, "24 lesson paragraphs, 4 project paragraphs and 4 unit checks. Drop the lowest five."),
          ("Unit projects", 40, "Four projects, 10% each. The group shares the score unless the work clearly wasn't shared."),
          ("Your Episode", 20, "The finished episode. Check each step on time, but score only the end."),
          ("Career notebook", 10, "Six pages. Full credit for a finished page. Don't grade opinions or plans.")]

SOLO = [("christopher-longhurst", "Take the vote on the three plans at dinner."),
        ("julia-adler-milstein", "An adult runs the timer. Then switch, so you can compare two people."),
        ("natalie-pageler", "Do Plan A and Plan B yourself."),
        ("ramesh-srinivasan", "Score the posts for Maya first, then for Leo."),
        ("jennifer-leonard", "Plan the 108 hours alone, then ask an adult what they would change."),
        ("alex-rosenblat", "Show your screen to someone at home and ask them to find a trick."),
        ("jathan-sadowski", "Argue as the owner, then the worker, then the buyer. Then write the deal."),
        ("berkeley-dietvorst", "Do the app and the cook."),
        ("daniel-whiteson", "Be the whole class. Flip 10 times for each of 20 pretend coins, then flip 10 more for any coin with 8 or more heads."),
        ("shohini-ghose", "This one needs two people for the game at the start.")]
