import time
import datetime as dt

# Cross-platform "beep" fallback
# On Windows, this will also try winsound if available; otherwise prints a terminal bell.
def beep():
    try:
        import winsound  # type: ignore
        winsound.Beep(1000, 700)  # freq, duration(ms)
        return
    except Exception:
        pass
    # Terminal bell (may be silent on some terminals)
    print("\a", end="", flush=True)


def parse_time_str(tstr):
    parts = tstr.strip().split(":")
    if len(parts) != 2:
        raise ValueError("Use HH:MM (24-hour)")
    h, m = map(int, parts)
    if not (0 <= h <= 23 and 0 <= m <= 59):
        raise ValueError("Hour 0-23, Minute 0-59")
    return h, m


def next_alarm_datetime(hour, minute):
    now = dt.datetime.now()
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if target <= now:
        target += dt.timedelta(days=1)
    return target


def main():
    print("===== Alarm Clock =====")
    while True:
        try:
            tstr = input("Enter alarm time (HH:MM 24-hour): ")
            hour, minute = parse_time_str(tstr)
            break
        except Exception as e:
            print("Error:", e)

    message = input("Optional message (press Enter to skip): ").strip()

    target = next_alarm_datetime(hour, minute)
    print(f"Alarm set for {target.strftime('%Y-%m-%d %H:%M')}\nWaiting...")

    # Wait loop (sleep in small chunks so Ctrl+C is responsive)
    while True:
        now = dt.datetime.now()
        if now >= target:
            break
        time.sleep(0.5)

    print("\n\n🔔 Alarm! 🔔")
    if message:
        print("Message:", message)

    # Ring for ~15 seconds
    for _ in range(15):
        beep()
        time.sleep(1)

    print("Done.")


if __name__ == "__main__":
    main()