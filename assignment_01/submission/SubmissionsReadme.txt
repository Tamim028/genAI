Assignment 1 studies how well prompts detect scientific conflicts.
Selected_Paper_Pairs lists three paper pairs and links to their PDFs.
gold/ contains the reference claim, conflict type, and evidence for each pair.
data/pairs.json holds the abstracts shared by both strategies.
src/ runs zero-shot and few-shot structured prompts using GPT-OSS 120B.
outputs/ contains all six JSON responses from GroqCloud.
results/ records the scores, scoring notes, and comparison table.
Both strategies matched 1 of 3 labels. Explanation scores averaged 3/5 and 4/5.
README.md shows how to reproduce the runs and regenerate the table.
report/ contains the draft. Submit the final two-page-max PDF and Git repository.
