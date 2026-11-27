"""Export every active TimeTree calendar to .ics and a simple events.json for Jarvis."""
import datetime as dt, hashlib, json, os
from zoneinfo import ZoneInfo
import icalendar, recurring_ical_events

TZ = ZoneInfo("Australia/Brisbane")

def to_events(cal, cal_name, start, end):
    out = []
    for ev in recurring_ical_events.of(cal).between(start, end):
        s = ev.get("DTSTART").dt
        e = ev.get("DTEND").dt if ev.get("DTEND") else None
        allday = not isinstance(s, dt.datetime)
        if not allday:
            s = s.astimezone(TZ) if s.tzinfo else s.replace(tzinfo=TZ)
            if isinstance(e, dt.datetime):
                e = e.astimezone(TZ) if e.tzinfo else e.replace(tzinfo=TZ)
        key = f"{ev.get('UID')}|{s.isoformat()}"
        out.append({
            "id": hashlib.sha1(key.encode()).hexdigest()[:16],
            "calendar": cal_name,
            "title": str(ev.get("SUMMARY", "")).strip() or "(untitled)",
            "date": s.strftime("%Y-%m-%d"),
            "time": "" if allday else s.strftime("%H:%M"),
            "endTime": "" if allday or not isinstance(e, dt.datetime) else e.strftime("%H:%M"),
            "location": str(ev.get("LOCATION", "")).strip(),
            "notes": str(ev.get("DESCRIPTION", "")).strip()[:500],
        })
    return out

def main():
    from timetree_exporter.api.auth import login
    from timetree_exporter.api.calendar import TimeTreeCalendar
    from timetree_exporter.calendar import Calendar
    from timetree_exporter.exporter import Exporter

    email, pw = os.environ.get("TIMETREE_EMAIL", "").strip(), os.environ.get("TIMETREE_PASSWORD", "")
    if not email or not pw:
        raise SystemExit("Missing secret(s): " + ", ".join(n for n, v in (("TIMETREE_EMAIL", email), ("TIMETREE_PASSWORD", pw)) if not v))
    print(f"Logging in as ***@{email.split('@')[-1]} (password length {len(pw)})")
    api = TimeTreeCalendar(login(email, pw))
    metas = [m for m in api.get_metadata() if m.get("deactivated_at") is None]
    os.makedirs("data", exist_ok=True)
    now = dt.datetime.now(TZ)
    start, end = now - dt.timedelta(days=7), now + dt.timedelta(days=120)
    events = []
    for m in metas:
        path = f"data/{m['alias_code']}.ics"
        Exporter(Calendar(api, m), path).export()
        with open(path, "rb") as f:
            events += to_events(icalendar.Calendar.from_ical(f.read()), m.get("name") or "TimeTree", start, end)
    events.sort(key=lambda x: (x["date"], x["time"]))
    with open("data/events.json", "w") as f:
        json.dump({"updated": now.isoformat(timespec="minutes"), "window": [start.date().isoformat(), end.date().isoformat()],
                   "calendars": [m.get("name") or "TimeTree" for m in metas], "events": events}, f, indent=1, ensure_ascii=False)
    print(f"Exported {len(events)} events from {len(metas)} calendar(s)")

if __name__ == "__main__":
    main()
