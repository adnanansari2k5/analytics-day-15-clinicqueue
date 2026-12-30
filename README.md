# ClinicQueue · Can you give visitors 48 minutes back?

Download [ClinicQueue.html](ClinicQueue.html), open it offline and slide from 0 to 8. Then reverse the visit durations. Would you still pick the same schedule?

![Wait by visit](chart.png)

## Finding
With 12 on-time arrivals and one room, the total wait across visitors falls from 72 to 24 minutes. Mean wait drops from 6 to 2 minutes and the longest wait from 12 to 6. The session ends at minute 120 in both cases.

The change moves appointments 2–4 and 7–9 eight minutes later, leaving less time between appointments 4 and 5 and between 9 and 10. Visitors 5 and 10 still wait six minutes each. The model measures time after scheduled arrival, not time from requesting an appointment.

## Where it breaks
Durations are deliberately patterned. With the same durations in reverse order, the changed schedule finishes at minute 136 versus 132 for equal spacing. Compare overtime and waiting across many actual duration patterns before considering any scheduling change. No clinical priorities, emergency visits or no-shows are modeled.

## Reproduce
Run `python analysis.py` with Python 3.10+ to generate results.csv for nine settings. Each start is max(scheduled time, previous finish). Times are minutes from opening. Run `node test.cjs` with Node 18+ to compare the embedded simulator against 108 Python rows and a reverse-order case. Use `python chart.py` with Pillow and matplotlib to rebuild the figure.

Adnan Alam · AI-assisted synthetic scheduling exercise · No patient records
