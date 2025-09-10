import datetime as dt

black = "\033[30m"
red = "\033[31m"
green = "\033[32m"
yellow = "\033[33m"
blue = "\033[34m"
magenta = "\033[35m"
cyan = "\033[36m"
white = "\033[37m"
default = "\033[0m"
grey = "\033[90m"


def timestamp_begin():
    inizio = dt.datetime.now()
    inizio1 = inizio.strftime("%H:%M:%S:%f")
    print(f"Ora inizio: {inizio1}")
    return inizio


def timestamp_end():
    fine = dt.datetime.now()
    fine1 = fine.strftime("%H:%M:%S:%f")
    print(f"Ora fine: {fine1}\n")
    return fine


def durata(inizio, fine):
    dur = fine - inizio
    # durata_ms = dur / dt.timedelta(microseconds=1)
    durata_s = dur.total_seconds()
    durata_m = str(durata_s // 60)
    resto_m = str(round(durata_s % 60, 2))
    print(f"Durata: {red + durata_m + default} minuti e {red + resto_m + default} secondi.")


if __name__ == '__main__':
    from mongo_db_lab.amazon_main import output_emoji
    d = output_emoji
    for k, v in d.items():
        print(f"{k}: {v}")
