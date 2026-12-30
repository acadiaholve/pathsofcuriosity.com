"""One small game for each job page (careers/*.html). The play itself is in js/job-games.js.

GAMES[slug] = (kind, question, data). `kind` is a function in js/job-games.js; the shared kinds read `data`:
  spot   lines: [words, wrong?, why]; inline: True shows them as running words; good: what to say for a fine one; end
  sort   bins, items: [words, bin number (None = no right answer), why], end
  order  items in the right order, end
  ask    tests: [label, result], guesses: [label, right?, reply], most (tests allowed), then
         word: what each test is called ("look" if left out)
  keep   items: [label, cost, keep it?, why], cap, unit, end
  slots  rows: [name, note, allowed slot numbers], slots, end
Rules: short, hands-on, no pay or job promises, numbers inside a game are made up unless a source is given here.
Sources: one breath every 6 seconds for an adult with a pulse, American Heart Association 2025 adult basic life support;
splitting $10, about half turn down offers under 30%, Hauert, Univ. of British Columbia; Pluto found by flipping between two
photos in 1930, Smithsonian National Air and Space Museum; "No vehicles in the park" is a law school puzzle from H. L. A. Hart (1958).
Never give medical advice in a game.
"""
N = None
GAMES = {
# ---------- Health ----------
"registered-nurse": ("watch", "Check on a patient. When do you call for help?", {}),
"respiratory-therapist": ("pulse", "Your patient can\u2019t breathe alone. Squeeze the bag once every 6 seconds, with no clock.", dict(ms=6000, n=4, label="Squeeze", quiet=0,
    end="That\u2019s the pace the American Heart Association teaches for adults. Under stress, most people want to go faster.")),
"medical-receptionist": ("slots", "Four callers, four times. Fit everyone in.", dict(slots=["9:00", "11:00", "2:00", "4:00"], rows=[
    ["Ana", "In school until 3:15", [3]], ["Mr. Bell", "Ride home leaves at noon", [0, 1]], ["Kai", "Only free after lunch", [2, 3]], ["Rosa", "Must come first, before eating", [0]]],
    end="Everyone fits! Now the phone rings again.")),
"medical-scribe": ("spot", "AI wrote this note. Tap the mistakes.", dict(before="The patient said: \u201cMy left knee has hurt since Monday. I took ibuprofen twice. I\u2019m allergic to penicillin.\u201d", lines=[
    ["Pain in the right knee.", 1, "It was the left knee."], ["Started Monday.", 0], ["Took ibuprofen two times.", 0], ["No known allergies.", 1, "Penicillin! Missing that could hurt someone."], ["Patient fell while running.", 1, "Nobody said that. AI made it up."]],
    good="That matches.", end="Clean note. Someone has to catch these.")),
"pediatrician": ("growth", "The dots are checkups. Which child needs a closer look?", {}),
"emergency-physician": ("order", "Four people walk in. Tap them in the order you\u2019d see them.", dict(items=["Can\u2019t catch her breath, lips turning blue", "Crushing chest pain and sweating", "Broken wrist", "Sore throat for three days"],
    end="Breathing first. The sore throat waits, even if it got here first.")),
"nurse-practitioner": ("ask", "\u201cI\u2019m always tired.\u201d You have time for three questions.", dict(most=3, word="question", tests=[["Sleep?", "\u201cBed at 11. I\u2019m on my phone until 2.\u201d"], ["Food?", "\u201cThree meals. I love breakfast.\u201d"], ["Mood?", "\u201cGood! Just sleepy.\u201d"], ["New medicine?", "\u201cNope.\u201d"], ["Exercise?", "\u201cSoccer twice a week.\u201d"]],
    then="What do you talk about first?", guesses=[["Putting the phone away at night", 1, "Yes. A cheap fix to try first, and a visit in two weeks to see if it worked."], ["Eating more", 0, "Nothing points to food."], ["Quitting soccer", 0, "Nothing says soccer is the problem."]])),
"physician-assistant": ("xray", "Tap the broken bone.", {}),
"veterinarian": ("ask", "Biscuit won\u2019t walk, and dogs can\u2019t say why. You can check three spots.", dict(most=3, word="check", tests=[["Ears", "Clean. He wags."], ["Teeth", "Fine. He licks you."], ["Belly", "Soft. No fuss."], ["Front paws", "Fine. He offers you one."], ["Back paws", "He pulls one away fast. Something small and sharp is in there."]],
    then="What do you do?", guesses=[["Take out a thorn", 1, "Out it comes. Biscuit walks, then steals a treat."], ["Clean his teeth", 0, "His teeth weren\u2019t the problem."], ["Change his food", 0, "His belly seemed fine. Look for where it hurts."]])),
"health-informatics-specialist": ("keep", "Nurses get so many pop-ups that they click past them all. Keep only three.", dict(cap=3, unit="pop-ups", items=[["Patient is allergic to this drug", 1, 1, "Turning off the allergy warning could hurt someone."], ["Your password expires in 30 days", 1, 0, "The password one can wait."], ["This dose is ten times the usual", 1, 1, "Nobody saw the giant dose."], ["Try our new color theme!", 1, 0, "Nobody needs a color theme mid-shift."], ["Two patients have the same name", 1, 1, "Two Maria Garcias got mixed up."], ["Rate this software", 1, 0, "The survey can go."]],
    end="Three that matter. Now people will read them.")),
"hospital-manager": ("alloc", "Nine nurses, three units. Cover every patient.", {}),
"chief-information-officer": ("keep", "You have $10 million. Spend it, then see what the year brings.", dict(cap=10, unit="million", money=True, items=[["Backup copies of every record", 4, 1, "Hackers locked your files in May. With no backups, you were down for weeks."], ["New phones for managers", 4, 0, "The phones were nice."], ["Train staff to spot fake emails", 2, 1, "Someone clicked a fake email in March."], ["Giant lobby screen", 3, 0, "The lobby looked great."], ["Fix the slow sign-in", 4, 1, "Staff lost ten minutes a shift to the slow sign-in."]],
    end="Hackers tried in May. You were back by lunch.")),
"epidemiologist": ("ask", "Ten people ate at a picnic. Five got sick. Check three foods.", dict(most=3, tests=[["Potato salad", "6 ate it. 5 got sick."], ["Burgers", "8 ate them. 4 got sick."], ["Lemonade", "10 drank it. 5 got sick."], ["Watermelon", "4 ate it. 2 got sick."], ["Chips", "6 ate them. 3 got sick."]],
    then="Which food do you test in the lab?", guesses=[["Burgers", 0, "Half who ate them were fine, and someone who skipped them got sick."], ["Potato salad", 1, "Everyone who got sick ate it, and only one person who ate it was fine."], ["Lemonade", 0, "Everyone drank it, so it can\u2019t tell the sick from the well."]])),
"biostatistician": ("luck", "This pill does nothing. Can luck make it look good?", {}),
"biomedical-engineer": ("beats", "Set the line so the watch counts all 8 heartbeats, and nothing else.", {}),
"clinical-psychologist": ("sort", "A client says, \u201cI bombed my audition.\u201d Would this keep them talking?", dict(bins=["Keeps them talking", "Shuts it down"], items=[["\u201cWhat was that like?\u201d", 0, "An open question lets them choose where to go."], ["\u201cAt least you tried!\u201d", 1, "Kind, but it skips over how they feel."], ["\u201cYou sound really let down.\u201d", 0, "They know you heard the feeling."], ["\u201cYou should practice more.\u201d", 1, "Advice too soon can feel like blame."], ["\u201cThat happened to me once\u2026\u201d", 1, "Now it\u2019s about you."], ["Say nothing for a moment", 0, "Quiet gives people room."]], end="Listening is a skill you can practice.")),
# ---------- Law and public life ----------
"community-organizer": ("sort", "You want something changed. Whose door do you knock on?", dict(bins=["City", "State", "Congress"], items=[["Fix a crosswalk", 0, "City streets are usually a city job."], ["The age to get a driver\u2019s license", 1, "Each state sets its own."], ["How someone becomes a U.S. citizen", 2, "That\u2019s national law, so start with your member of Congress."], ["Park opening hours", 0, "Most local parks are run by a city or county."], ["The national minimum wage", 2, "Congress sets that one. States can go higher."], ["How many school days are in a year", 1, "Mostly a state rule."]], end="Finding the right door is half the work.")),
"lawyer": ("spot", "Your friend\u2019s band got a contract. Tap the parts you\u2019d fight.", dict(lines=[["The band plays three shows in June.", 0], ["The company owns every song the band ever writes.", 1, "Ever? Even songs from ten years from now?"], ["The band gets paid within 30 days.", 0], ["The company can change this contract at any time.", 1, "Then it isn\u2019t much of a promise."], ["The band pays all costs, with no limit.", 1, "\u201cNo limit\u201d should always worry you."]],
    good="That one\u2019s reasonable.", end="You just saved the band. Lawyers do more reading than shouting.")),
"judge": ("lean", "Did Sam\u2019s dog wreck the garden? Decide after each piece of evidence.", {}),
"judicial-law-clerk": ("sort", "The sign says \u201cNo vehicles in the park.\u201d Does it cover this?", dict(bins=["Covered", "Not covered"], items=[["An ambulance", N, "Most people let it in. But the sign doesn\u2019t say so."], ["A skateboard", N, "It has wheels and carries a person. Hmm."], ["A stroller", N, "If wheels are enough, this counts too."], ["A tank on display as a memorial", N, "It can\u2019t move. Is it still a vehicle?"], ["A drone", N, "Is it even in the park if it\u2019s above it?"]], end="No right answers! Law students have argued over this sign since 1958.")),
"policy-analyst": ("trade", "Write a phone rule for school. Get every group to 65 or more.", {}),
"ai-auditor": ("ask", "A hiring AI scores r\u00e9sum\u00e9s. Send the same one, change one thing, and catch it being unfair.", dict(most=3, tests=[["Change the name", "Score: 82. Same as before."], ["Change the hobby", "Score: 82. Same as before."], ["Change the ZIP code", "Score: 57. It dropped 25 points!"], ["Change the font", "Score: 82. Same as before."], ["Change the phone number", "Score: 82. Same as before."]],
    then="What goes in your report?", guesses=[["It judges people by name", 0, "Test the name. Does the score move?"], ["It judges people by where they live", 1, "Got it. Where you live says nothing about how well you\u2019d do the job."], ["It\u2019s fair", 0, "Same person, different score. Something\u2019s wrong."]])),
"journalist": ("sort", "Which of these could you check?", dict(bins=["Can check it", "Just an opinion"], items=[["\u201cThe mayor canceled the parade.\u201d", 0, "Call the mayor\u2019s office. Ask to see it in writing."], ["\u201cIt was the best parade ever.\u201d", 1, "Best to whom? You can quote it, not prove it."], ["\u201c2,000 people came.\u201d", 0, "Who counted, and how?"], ["\u201cThe floats were ugly.\u201d", 1, "That\u2019s taste."], ["\u201cThe parade cost $40,000.\u201d", 0, "City budgets are usually public. Go look."], ["\u201cThe city wastes money.\u201d", 1, "One person\u2019s waste is another\u2019s parade."]], end="Reporters print opinions too. They just say whose they are.")),
# ---------- Money, people and learning ----------
"rideshare-driver": ("offers", "One hour. Say your car costs 30 cents a mile. Which rides do you take?", {}),
"bank-loan-officer": ("loan", "Your customer needs $12,000 for a car and can pay $300 a month. Pick the years.", {}),
"research-assistant": ("spot", "Clean this data. Tap the rows that can\u2019t be right.", dict(before="Survey of 9th graders: age, hours of sleep", lines=[["Age 14, 8 hours", 0], ["Age 15, 7 hours", 0], ["Age 140, 8 hours", 1, "A typo, probably 14. Check before you fix it."], ["Age 14, 31 hours", 1, "There are only 24 in a day."], ["Age 14, 5 hours", 0, "Low, but real. Don\u2019t delete data just because it\u2019s odd."], ["Age 15, \u201clots\u201d", 1, "You can\u2019t average \u201clots.\u201d"]],
    good="That could be true.", end="Clean! Most data starts out messy.")),
"high-school-teacher": ("mind", "A student wrote this. What will the same student write next?", {}),
"school-counselor": ("slots", "Build Jo\u2019s day. Every class has to fit.", dict(slots=["1st", "2nd", "3rd", "4th"], rows=[
    ["Biology", "Taught 1st or 3rd", [0, 2]], ["Math", "Not first thing, please", [1, 2, 3]], ["Band", "Only 3rd", [2]], ["English", "Taught 2nd or 3rd", [1, 2]]], end="It works! Jo’s day fits, and you made it happen.")),
"college-professor": ("spot", "\u201cStudy proves music makes you smarter!\u201d Tap the weak spots.", dict(lines=[["We tested six people.", 1, "Six is tiny. Luck could explain it."], ["They were all our friends.", 1, "Friends want to help you be right."], ["Everyone took the same quiz.", 0, "Good. That part is fair."], ["Nobody took it without music.", 1, "Then there\u2019s nothing to compare."], ["We shared all our data.", 0, "Good. Now others can check it."]], good="", end="Send it back with kind notes. Professors do this for each other.")),
"economist": ("split", "You have $10 to share with a stranger. If they say no, nobody gets anything.", {}),
"ethnographer": ("notice", "Watch this caf\u00e9 as long as you like. Then see what you noticed.", {}),
"financial-analyst": ("ask", "Two lemonade stands want your $50. Look at three numbers.", dict(most=3, tests=[["Sales", "Sunny Stand: $200 a week. Tiny Stand: $90."], ["Costs", "Sunny Stand: $190 a week. Tiny Stand: $40."], ["Sign", "Sunny Stand\u2019s is neon. Tiny Stand\u2019s is cardboard."], ["Debt", "Sunny Stand owes $500. Tiny Stand owes nothing."], ["Followers", "Sunny Stand: 3,000. Tiny Stand: 12."]],
    then="Who gets the money?", guesses=[["Sunny Stand", 0, "It sells more, but it keeps only $10 a week. Did you check costs?"], ["Tiny Stand", 1, "It keeps $50 a week and owes nothing. Boring can be good."]])),
"management-consultant": ("line", "The sandwich line is slow. You get two helpers. Where do they go?", {}),
# ---------- Science and technology ----------
"project-manager": ("late", "Tap a job to make it one week late. Which ones delay the show?", {}),
"software-developer": ("sort", "A ticket site asks for your age. Is this a bug?", dict(bins=["Bug", "Works fine"], items=[["You type 15. It says: Student ticket.", 1, "Just what we want."], ["You type \u22125. It says: Child ticket.", 0, "Nobody is minus five."], ["You leave it blank. It says: Please enter your age.", 1, "Good, it asks nicely."], ["You type 999. It says: Senior ticket.", 0, "It should ask again."], ["You type \u201cten.\u201d The page freezes.", 0, "People will type anything. Plan for it."], ["You type 0. It says: Babies get in free.", 1, "Zero is a real age."]], end="Breaking things on purpose is part of the job.")),
"information-security-analyst": ("spot", "Is this email real? Tap what gives it away.", dict(lines=[["From: help@schoo1-support.example", 1, "That\u2019s the number 1, not an L."], ["Hello student,", 0, "A bit odd, but some real emails do this."], ["Your account closes in 10 minutes!", 1, "Rushing you is the oldest trick."], ["We\u2019re here if you have questions.", 0], ["Reply with your password.", 1, "No real help desk asks for that."]], good="That line isn\u2019t the problem.", end="Caught it. Don\u2019t click. Report it.")),
"computer-scientist": ("guess", "Think of a number from 1 to 100. I\u2019ll find it in seven tries or fewer.", {}),
"electrical-engineer": ("led", "Light the LED without burning it out.", {}),
"chemical-engineer": ("tank", "It worked in a jar. Now make as much as you can without overheating.", {}),
"physicist": ("bump", "A new particle is hiding in one bar. Collect data, then tap the bar.", {}),
"astronomer": ("blink", "Two photos, two nights. Tap the dot that moved.", {}),
# ---------- Trades ----------
"electrician": ("probe", "The lamp is dead. The wire is broken somewhere. Test points until you know where.", {}),
"plumber": ("pipes", "Tap the pipes to turn them. Get water to the tap.", {}),
"machinist": ("lathe", "Cut this rod to 10.00 mm. You can\u2019t put metal back.", {}),
"farm-equipment-mechanic": ("ask", "The tractor clicks but won\u2019t start, and rain is coming. Make three checks.", dict(most=3, word="check", tests=[["Fuel", "Half a tank."], ["Battery", "Strong. The lights are bright."], ["Battery cable", "Loose, and covered in crust."], ["Tires", "Fine."], ["Error screen", "\u201cLow voltage at starter.\u201d"]],
    then="What do you fix?", guesses=[["Put in a new battery", 0, "It costs plenty, and the old one is strong."], ["Clean and tighten the cable", 1, "Vroom. Five minutes, no new parts."], ["Add fuel", 0, "There\u2019s half a tank."]])),
"farmer": ("farm", "Plant 10 fields. You don\u2019t get to pick the weather.", {}),
"chef": ("timers", "Dinner for four. Start each dish so everything is hot at the same time.", {}),
# ---------- Arts and media ----------
"cartoonist": ("face", "Move two lines. How is this character feeling?", {}),
"musician": ("pulse", "Tap with the light for four beats. Then it stops, and you keep going.", dict(ms=600, n=12, label="Tap", quiet=4, end="Drummers practice this for years.")),
"podcast-producer": ("spot", "Tap everything you\u2019d cut from this recording.", dict(inline=True, lines=[["So,", 0], ["um,", 1, "Cut."], ["the black hole", 0], ["[phone buzzes]", 1, "Cut."], ["was,", 0], ["like,", 1, "Cut."], ["thirty times", 0], ["thirty times", 1, "Cut. Once is enough."], ["heavier than", 0], ["[cough]", 1, "Cut."], ["our sun.", 0]], good="Keep that. The sentence needs it.", end="\u201cSo, the black hole was thirty times heavier than our sun.\u201d Much better.")),
"writer": ("story", "Tell a story in exactly six words.", {}),
}
