REMINDERS = """Anju, one step. That's all you need right now.
Girl, close Pinterest. Open your laptop.
You said you wanted this. Remember?
Your dreams need your participation.
Don't compare your chapter one to somebody else's chapter twenty.
Five minutes of action is better than five hours of imagining.
You are not behind. But you do need to begin.
Future Anjali is counting on today's Anjali.""".splitlines()

def lines(s):
    return s.strip().splitlines()

CHAPTERS = [
("No more overthinking", lines("""
You don't need another sign. This is your sign. START.
Stop rehearsing your life in your head. Go LIVE it.
Let them think whatever they want. You have a life to build.
Not every opinion deserves a place in your mind.
Overthinking won't build the life you're dreaming about. Action will.
You are allowed to be a beginner. Just don't remain one forever.""")),
("Get out of your comfort zone", lines("""
Your comfort zone is beautiful, but your dreams are waiting outside it.
Do it scared. Do it imperfectly. Just do it.
Growth begins where excuses end.
Nobody is coming to build your dreams. Get up.
You cannot become her while repeating the habits of your old self.
Choose discipline over temporary comfort.""")),
("Start from scratch", lines("""
Starting from zero doesn't mean you're a failure. It means you're brave enough to begin again.
Your past is a chapter, not your entire story.
You don't have to have everything figured out to take the first step.
Build quietly. Improve daily. Surprise yourself.
No experience? Learn. No confidence? Practise. No progress? Try again.""")),
("No pain, no growth", lines("""
The life you want requires a version of you that you're still building.
Some days you will be motivated. Other days, you must be committed.
Hard work today is self-respect for tomorrow.
You cannot expect extraordinary results from ordinary effort.
Discipline is choosing what you want most over what you want now.""")),
("Become HER", lines("""
Become the woman your younger self needed.
She stopped waiting for permission and started creating opportunities.
Less explaining. More achieving.
She is not competing. She is becoming.
Make yourself proud in ways nobody gets to see.
One day, your current struggles will become your favourite comeback story.""")),
]
ALL = REMINDERS + [q for _, qs in CHAPTERS for q in qs]
