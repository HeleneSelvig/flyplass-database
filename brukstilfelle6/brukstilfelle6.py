import sqlite3

def hent_ruter(flyplass, ukedag, retning):
    with sqlite3.connect('flydb.sqlite') as con:
        cur = con.cursor()

        if retning == "avgang":
            cur.execute("""
                SELECT d.Flyrutenummer, d.PlanlagtAvgangstid, d.PlanlagtAnkomsttid, d.AvgangsFlyplass, d.AnkomstFlyplass
                FROM Delflyrute d
                JOIN Flyrute f ON d.Flyrutenummer = f.Flyrutenummer
                WHERE d.AvgangsFlyplass = ? AND f.Ukedagskode = ?
                ORDER BY d.Flyrutenummer, d.Nummer
            """, (flyplass, ukedag))
        elif retning == "ankomst":
            cur.execute("""
                SELECT d.Flyrutenummer, d.PlanlagtAvgangstid, d.PlanlagtAnkomsttid, d.AvgangsFlyplass, d.AnkomstFlyplass
                FROM Delflyrute d
                JOIN Flyrute f ON d.Flyrutenummer = f.Flyrutenummer
                WHERE d.AnkomstFlyplass = ? AND f.Ukedagskode = ?
                ORDER BY d.Flyrutenummer, d.Nummer
            """, (flyplass, ukedag))
        else:
            print("Feil input for retning. Skriv enten 'avgang' eller 'ankomst'")
            return

        ruter = {}
        for rutenr, avgangstid, ankomsttid, avgangsflyplass, ankomstflyplass in cur:
            if rutenr not in ruter:
                ruter[rutenr] = {
                    "avgangstid": avgangstid,
                    "ankomsttid": ankomsttid,
                    "flyplasser": [avgangsflyplass, ankomstflyplass]
                }
            else:
                ruter[rutenr]["flyplasser"].append(ankomstflyplass)

        for rutenr, info in ruter.items():
            print(f"Rutenummer: {rutenr}")
            print(f"Avgangstid: {info['avgangstid']}, Ankomsttid: {info['ankomsttid']}")
            print("Flyplasser på ruten:", " -> ".join(info['flyplasser']))
            print("-")

if __name__ == "__main__":
    flyplass = input("Skriv inn flyplasskode [BOO, BGO, OSL, SVG, TRD]: ").upper()
    ukedag = int(input("Skriv inn ukedag som tall [1-7]: "))
    retning = input("Skriv inn retning [avgang/ankomst]: ").lower()
    hent_ruter(flyplass, ukedag, retning)
