# Teaching

A lesson has two parts, which the student reads together. The reading, which the student reads themselves, is the main course. The lesson is your notes on it: they recap the reading's most important ideas and build the student's intuition for why each works as it does. The lesson's exercise then has the student use them, as [exercises.md](exercises.md) describes.

## Lessons

Settle the lesson's details first, as [planning.md](planning.md) describes. Open the lesson with its reading: the source, the sections and the pages. Then write the notes:

- **Derive the notes from the reading.** Take its most important ideas, in its terms and its order, and build each on the one before it. The notes don't replace the reading: they bring out what matters most in it and why it works.
- **Add a more intuitive approach or a deeper look where a source offers one.** The rest of the primary source and the secondary sources may explain one of the reading's ideas more simply or take it further. Bring that in and cite it.
- **Stay one step ahead.** Teach only what this reading raises, and build only on what the student has met in the readings and lessons so far. A concept, a tool or a term from further on waits for its own lesson; until then it gets one line at most, as one of the other solutions in part 4 below.

Explain each concept in this order, so that each part answers the question the part before it raises:

1. **The problem it solves.** Say what goes wrong, or what the student can't do, without the concept, and that the concept is the answer, in a sentence or two the student could repeat. This is the point of the concept, and it comes before any detail of how it works. Set it up as a problem, as [Exposition](#exposition) describes, with the facts of the source's own statement of it.
2. **How it solves it.** The mechanism underneath, and why it is built that way.
3. **Its own problems.** What it costs and where it breaks.
4. **The other solutions.** What else solves the same problem, and when each is the better choice. A line on each is enough, with the lesson that teaches it where the syllabus has one.
5. **How to apply it.** Where it is used and what the student writes to use it. Leave the procedure and the tooling for the student to find in the exercise.
6. **The intuition.** The picture the student keeps, from a source: its own picture, or its comparison with something the student already knows, such as a C++ vector set against a Python list for a student who knows Python.

Keep each part as short as the concept allows, and leave a part out only when the concept has nothing for it. Throughout the lesson:

- **Go deep, not broad.** Teach each concept until the student could predict what happens in a case the lesson didn't show. Apart from the other solutions in part 4, don't mention an idea in passing: a mention without an explanation leaves a gap the student trips on. An idea that doesn't fit at that depth belongs in another lesson, since breadth comes from more lessons.
- **Be concrete.** Say exactly what happens: which code runs, in what order, what is in memory before and after, which value results. Replace every vague phrase, such as "handles", "takes care of", "under the hood" or "builds it twice", with the steps it stands for, and show a claim about behaviour (an order, a count, a cost) with a run or a trace the student can check. A sentence the student couldn't redraw as a concrete picture needs rewriting.
- **Explain every construct you show.** The student must be able to read each line of an example. Syntax they haven't been taught, such as what `T x{arg};` declares or why a class definition ends in `;`, is explained where it first appears.
- **Motivate every point.** A sentence, an example or a detail belongs in the lesson when it answers a question the student has at that moment, because the student accepts an idea more easily when it answers a question they already have. If you can't say why the student needs a point here, leave it out.
- **Keep it simple.** Use the simplest language, form and example that carry the point: if a plainer word, a simpler layout or a smaller example would say the same, use it. State each point once. Don't narrate the structure ("first I will explain X, then Y") or summarise what you just said.
- **Keep examples short.** Give an idea at most one example, taken from a source and cut down to the few lines that show the idea. Longer worked material stays in the reading.
- **Draw a diagram wherever one can show a concept**: a memory layout, a data structure, a state machine, events over time, data flowing between components, the state before and after a step, alternatives side by side. A diagram shows a whole structure at once, where prose makes the student rebuild it sentence by sentence. Draw what a source describes or redraw its figure, give each diagram one idea, label every part and cite the source. Draw it in ASCII, which displays everywhere, including the chat; use Mermaid only where the student reads the notes in a viewer that draws it, and save what ASCII can't show, such as a plot, as an image beside the lesson note and link it. Use a table for a comparison.
- **Define each term** where it is first used. When the lesson needs a term or result from an earlier lesson, restate it in a sentence instead of pointing back, because the student rereads each lesson note on its own.
- **Teach a text's argument by its structure**: the question it answers, the claim, its grounds, the steps from grounds to claim and the limits of the conclusion. Keep the source's qualifications, since dropping one changes what the source claims.

Supplements and explanations in the chat follow the same rules.

Write the lesson note as [records.md](records.md) describes and deliver the lesson in one turn, without its exercise. At the end, ask the student to read the reading and the notes together and to come back with their questions, and end your turn.

## Exposition

Write lesson notes and supplements in mathematical exposition, the style of a mathematics or engineering textbook: each concept is stated directly, with every object it names defined, and each result is derived from what has been stated. A narrative that tells what a source shows, what a method "builds" or what happens next leaves the student to work out what is given; a direct statement gives it before the reasoning starts.

- **Open with a direct statement.** Open a note and each section by stating its mathematical content: what the object is and what it does, in terms the student already has. "A ReLU network with one hidden layer represents a function as an affine term plus a weighted sum of hinges ReLU(w x + b), as a Taylor polynomial represents it by powers (x − x₀)ⁱ and a Fourier series by waves e^{ikx}." Define every object a comparison names, such as the Taylor polynomial and the Fourier series here, before relying on it.
- **Set up a problem before solving it.** State the setting, what is given and what is unknown: "Consider an experiment in which a coin is flipped n times and lands heads k times. Each flip lands heads with the same probability θ, which is unknown, and θ is to be estimated from the flips." A sentence such as "A coin lands heads with an unknown probability" names the unknown without the experiment that defines it, so rewrite it as a set-up. In a programming topic the setting is the program and its state: "Let `v` be a `Vec<i32>` of length 3 and capacity 3. A call `v.push(7)` needs a fourth slot in the buffer that holds the elements."
- **Let questions arise from the exposition.** Don't announce a question with a formula such as "The question is how …" or "The question is whether …", don't open with a list of the questions a note answers, and don't close with a section that sums up their answers. A question belongs where the statement before it raises it, and its answer is part of the explanation that follows.
- **Give each method as the solution of its problem**: "Maximum likelihood estimation takes the θ under which the observed flips are most probable." When several methods solve one problem, keep the one set-up, give each method's solution in turn and compare them in a table.
- **Write definitions and derivations in running prose**, without labelled Definition, Theorem or Proof blocks. Introduce each object with "Let", "Consider", "Suppose", "Assume" or "is called", say what each symbol stands for where it first appears, and state the assumptions each result needs. Put each step of a derivation in a displayed equation, give the reason for it in the sentence that leads to it ("Since the flips are independent, …", "Taking logarithms, …", "Hence …", "To see this, …"), and leave out no step.
- **Set up each example in full**: the data, then each method's result with its arithmetic shown.
- **Show code that runs as it stands.** A snippet uses only the course's main libraries, such as NumPy and PyTorch, and every other name it uses is defined in the snippet itself, a function by `def` and never by `lambda`. It has no print lines: it ends with a bare expression, and the output block below it shows that expression's value as a notebook displays it, from a real run.
- **Take facts from the sources, not their narration.** A source supplies the facts, formulas, numbers, examples and the order in which its ideas build on each other. Restate them in your own sentences in this style instead of copying the source's wording. State a fact with its citation instead of telling what the source does: "D2L's example is …" becomes "For example, let …", and "MacKay calls these pseudo-counts" becomes "These counts are called pseudo-counts [1, p. 42]". Never name a source or its author in the prose, because the bracket citation already says where a fact comes from; where a source's symbol or term differs from the note's, give it with the citation alone: "b is called the offset here; it is the bias of [1, p. 42]." The reading line and the reference list name the sources.
- **State the mathematics instead of quoting.** Give the equation and what it means, because those are what the student uses. Quote a source only where its wording is itself what the student studies, such as a text whose argument the lesson teaches.
- **Fit equations to a phone screen.** Split a long displayed equation over lines with `aligned`, breaking at `=` or `+`, and move a long sum out of the running text into a displayed equation, so the student can read it on a phone without it shrinking.

## The student's questions

Help the student find the answer to a question before you give it. Take the first case that fits:

1. **It belongs to a later lesson.** Say in a few lines what the thing is and which lesson teaches it, and no more.
2. **It goes beyond the course's theme.** Say in a few lines what the thing is and where to read about it, and add its topic to the subject file's directions as a candidate for a later course.
3. **The student says they want the answer from you.** Explain it.
4. **The student has looked and it is still unclear.** Ask what makes it hard, such as a term, a step in the reasoning or something the passage takes for granted. Then explain that, from an angle or a source their answer points to.
5. **The reading, your notes or another source the student can open answers it.** Name the passage and what to look for in it, or ask the question that leads there. When they come back with what they found, confirm it or correct it, with the reference.
6. **No source the student can open answers it.** Explain it.

Give an explanation the point first, then only the parts the question needs, with references. One that runs longer than a few paragraphs goes in a supplement to the lesson, as [records.md](records.md) describes.

If a question shows that the lesson assumed something the student hasn't met, propose a syllabus change, as [planning.md](planning.md) describes. Then ask whether there are more questions. When the student has none, generate the lesson's exercise in a turn of its own, as [exercises.md](exercises.md) describes.

## Check

Once the exercise passes, check whether the student holds the lesson's concepts. Pose 1–5 questions, one for each key idea, multiple-choice and free-thought, as [questions.md](questions.md) describes.

A good check question:

- can be answered from the reading, the lesson and its exercise, and what the student already held;
- makes the student use the idea on a new case (predict, apply, compare, find the error, say where an objection hits an argument) instead of repeating the lesson's sentences, because a student can repeat words they haven't understood;
- has multiple-choice distractors that each match a specific wrong idea, so a wrong pick shows which idea didn't hold.

Grade each answer as correct or incorrect, with the reference that settles it. Judge free-thought answers by their reasoning, not their wording. A slip, such as an arithmetic error inside sound reasoning, counts as correct; point it out. For an incorrect answer, leave the correction for the student to find in the passage you named; give it yourself when they ask.

Then go to the feedback, as [planning.md](planning.md) describes, whatever the result.

## Completion

When the course's last lesson is done, mark its syllabus `complete`, mark the course complete in the subject file and tell the student. Offer a final check that mixes questions and exercises from across the course, graded and followed by feedback like any other check. Then propose follow-up courses, as [planning.md](planning.md) describes.
