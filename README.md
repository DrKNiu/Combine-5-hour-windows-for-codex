# Wake Codex at 5 a.m. Stay in bed. 
# One morning, two five-hour windows.

Run `c5h.py` at **10:00 p.m.** with a seven-hour interval. It asks Codex to
say hi immediately and again at **5:00 a.m.** while you sleep.

**One morning, two five-hour windows.** If the 5:00 a.m. greeting starts a
new usage window, you can sit down at 8:00 a.m., use the last two hours of
that window, and keep working after the 10:00 a.m. reset. Check
**Settings → Usage** for your [plan’s actual limits and reset time](https://learn.chatgpt.com/docs/pricing#included-usage).
The script controls when it sends greetings. It can’t force a reset or
increase your allowance.

## Set it up tonight

In [c5h.py](c5h.py), replace the hourly default (`INTERVAL_SECONDS = 60 * 60`)
with this line and save the file.

```python
INTERVAL_SECONDS = 7 * 60 * 60  # 7 hours = 25,200 seconds
```

At **10:00 p.m.**, open a terminal in this folder and run

```bash
python c5h.py
```

Keep the computer awake and the terminal open overnight. Press **Ctrl+C**
after the morning greeting to stop. Otherwise the next greeting goes out
at noon, then 7:00 p.m., then 2:00 a.m. the following day.

`INTERVAL_SECONDS` sets the time between greetings. **The first greeting
always goes out at launch.** Starting at 11:00 p.m. instead? Use
`6 * 60 * 60` to reach 5:00 a.m. Restart the script after changing the value.

## How it runs

Use Python 3 and a signed-in Codex CLI that supports `--ephemeral` and
`--effort`. No extra Python packages, thread ID, open conversation, or
running Codex daemon are required.

Each greeting asks GPT-6 Luna (`gpt-6-luna`, low reasoning effort) to say
hi and name its model in a fresh temporary session. The reply appears in
the terminal. If a request fails, the script prints the error and tries
again at the next interval.

From another directory on this computer, run
`python /mnt/hgfs/useless/chatgpt/c5h.py`. The older `say-hi.py` and
`say_hi.py` scripts use their own interval setting.
