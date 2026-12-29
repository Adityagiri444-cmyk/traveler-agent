"""trips chalata hai."""

from brain import ask
from diary import read_lessons, save_lesson

answer = ask("Tell me one useful fact about AI agents in one line.")
save_lesson(answer, "gemini")

for row in read_lessons():
    print(row)
