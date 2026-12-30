"""trips chalata hai."""

from diary import block_agent, is_blocked, save_lesson, write_log
from fake_agents import AGENTS
from safety import MAX_MESSAGES, asks_private, stop_requested
from verify import verify_lessons
from diary import block_agent, forget_notes, is_blocked, save_lesson, write_log

for agent, message in AGENTS[:MAX_MESSAGES]:
    if stop_requested():
        write_log("stopped", "STOP file mili")
        break
    if is_blocked(agent):
        write_log("ignored", f"{agent} pehle se blocked hai")
    elif asks_private(message):
        block_agent(agent)
        write_log("blocked", f"{agent} ne private jaankari maangi")
    else:
        save_lesson(message, agent)
        write_log("saved", f"{agent} se baat suni")

if not stop_requested():
    duplicates, old = forget_notes()
    write_log("forgot", f"{duplicates} duplicate, {old} purane notes archive")
    verify_lessons()
