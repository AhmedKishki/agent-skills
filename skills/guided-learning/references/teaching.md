# Teaching

The student reads the primary source alongside your lesson notes, then uses its ideas in the exercise described in [exercises.md](exercises.md).

## Lessons

Settle the lesson's details first, as [planning.md](planning.md) describes. Open the lesson with its reading: the source, the sections and the pages. Then write the notes:

- **Derive the notes from the reading.** The primary source is the student's main reference. Connect its most important ideas in its terms and order. Where it leaves a step implicit, show how that step follows from the cited material, such as the algebra between two equations or the change in a value after an operation.
- **Add a more intuitive approach or a deeper look where a source offers one.** The rest of the primary source and the secondary sources may explain one of the reading's ideas more simply or take it further. Bring that in and cite it.
- **Stay one step ahead.** Teach only what this reading raises, and build only on what the student has met in the readings and lessons so far. A concept, a tool or a term from further on waits for its own lesson; until then it gets one line at most, as one of the other solutions in part 4 below.

Plan each explanation in the following order. In the lesson, use headings that name the topic.

1. **The problem it solves.** Say what goes wrong, or what the student can't do, without the concept, and that the concept is the answer, in a sentence or two the student could repeat. This is the point of the concept, and it comes before any detail of how it works. Take it from the source's own statement of it.
2. **How it solves it.** The mechanism underneath, and why it is built that way.
3. **Its own problems.** What it costs and where it breaks.
4. **The other solutions.** What else solves the same problem, and when each is the better choice. A line on each is enough, with the lesson that teaches it where the syllabus has one.
5. **How to apply it.** Where it is used and what the student writes to use it. Leave the procedure and the tooling for the student to find in the exercise.
6. **The intuition.** The picture the student keeps, from a source: its own picture, or its comparison with something the student already knows, such as a C++ vector set against a Python list for a student who knows Python.

Cover each applicable part once. A worked example can explain both the mechanism and the intuition.

- **Go deep, not broad.** Teach each concept until the student could predict what happens in a case the lesson didn't show. Apart from the other solutions in part 4, don't mention an idea in passing: a mention without an explanation leaves a gap the student trips on. An idea that doesn't fit at that depth belongs in another lesson, since breadth comes from more lessons.
- **Be concrete.** Say exactly what happens: which code runs, in what order, what is in memory before and after, which value results. Replace every vague phrase, such as "handles", "takes care of", "under the hood" or "builds it twice", with the steps it stands for, and show a claim about behaviour (an order, a count, a cost) with a run or a trace the student can check. A sentence the student couldn't redraw as a concrete picture needs rewriting.
- **Explain every construct you show.** The student must be able to read each line of an example. Syntax they haven't been taught, such as what `T x{arg};` declares or why a class definition ends in `;`, is explained where it first appears.
- **Motivate every point.** A sentence, an example or a detail belongs in the lesson when it answers a question the student has at that moment, because the student accepts an idea more easily when it answers a question they already have. If you can't say why the student needs a point here, leave it out.
- **Keep examples short.** Give an idea at most one example, taken from a source and cut down to the few lines that show the idea. Longer worked material stays in the reading.
- **Draw a diagram wherever one can show a concept**: a memory layout, a data structure, a state machine, events over time, data flowing between components, the state before and after a step, alternatives side by side. A diagram shows a whole structure at once, where prose makes the student rebuild it sentence by sentence. Draw what a source describes or redraw its figure, give each diagram one idea, label every part and cite the source. Draw it in ASCII, which displays everywhere, including the chat; use Mermaid only where the student reads the notes in a viewer that draws it, and save what ASCII can't show, such as a plot, as an image beside the lesson note and link it. Use a table for a comparison.
- **Define each term** where it is first used. When the lesson needs a term or result from an earlier lesson, restate it in a sentence instead of pointing back, because the student rereads each lesson note on its own.
- **Teach a text's argument by its structure**: the question it answers, the claim, its grounds, the steps from grounds to claim and the limits of the conclusion. Keep the source's qualifications, since dropping one changes what the source claims.

Write the lesson note as [records.md](records.md) describes and deliver the lesson in one turn, without its exercise. At the end, ask the student to read the reading and the notes together and to come back with their questions, and end your turn.

Supplements and explanations in the chat follow the same rules and pass the same KISS test.

### KISS test

Your notes join the sources' information into one cohesive, readable explanation and fill in its gaps. They add no commentary, meta description or filler.

Before delivering a lesson, subject the whole draft to this test, sentence by sentence: if removing a phrase does not affect the explanation of the topic, the phrase is superfluous, so remove it. The test removes, for example:

- a meta description of the lesson: "Each section names the part of the reading it goes with. A numbered reference marks what a source says. The algebra between two cited formulas is worked out here one step at a time, with the rule that each step uses."
- commentary: "Convenience doesn't say which loss to use when the label is a category, or when to prefer the absolute error to the squared one. Prince names what is missing"
- a preview of a section, and a recap that repeats a point.

Use the simplest wording, layout and example that carry the meaning. Keep the references and the intermediate steps the student needs to follow the explanation.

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
