import requests

ERGAST_URL = "https://api.jolpi.ca/ergast/f1/2025/qualifying.json"

def gl_fetch_results(offset=0):
    try:
        url = f"{ERGAST_URL}?offset={offset}&limit=10"
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()

        data = resp.json()
        races = data.get("MRData", {}).get("RaceTable", {}).get("Races", [])

        if not races:
            raise ValueError("Nincs tobb elerheto futam.")

        race = races[0]
        quali = race.get("QualifyingResults", [])

        results = []
        for q in quali:
            driver = q.get("Driver", {})
            constructor = q.get("Constructor", {})

            results.append(
                {
                    "name": f"{driver.get('givenName')} {driver.get('familyName')}",
                    "team": constructor.get("name"),
                    "q1": q.get("Q1"),
                    "q2": q.get("Q2"),
                    "q3": q.get("Q3"),
                    "position": int(q.get("position")),
                }
            )

        return race, results

    except Exception as exc:
        raise RuntimeError(f"GL API hiba: {exc}") from exc


def gl_convert_laptime(t):
    if not t:
        return None
    m, s = t.split(":")
    return float(m) * 60 + float(s)


def gl_max_q3(results):
    times = [gl_convert_laptime(r.get("q3")) for r in results if r.get("q3")]
    if not times:
        return 1
    return min(times)
