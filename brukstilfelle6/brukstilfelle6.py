import sqlite3


def finn_flyruter(flyplass, ukedag, retning):
    conn = sqlite3.connect("flydb.sqlite")
    cursor = conn.cursor()

    if retning == "avgang":
        query = """
        SELECT d.Flyrutenummer, d.PlanlagtAvgangstid, GROUP_CONCAT(d.AnkomstFlyplass, ', ') AS Destinasjoner
        FROM Delflyrute d
        JOIN Flyrute f ON d.Flyrutenummer = f.Flyrutenummer
        WHERE d.AvgangsFlyplass = ? AND f.Ukedagskode LIKE '%' || ? || '%'
        GROUP BY d.Flyrutenummer, d.PlanlagtAvgangstid
        ORDER BY d.PlanlagtAvgangstid;
        """
        tidstype = "Avgangstid"
    else:
        query = """
        SELECT d.Flyrutenummer, d.PlanlagtAnkomsttid, GROUP_CONCAT(d.AvgangsFlyplass, ', ') AS Opprinnelsessteder
        FROM Delflyrute d
        JOIN Flyrute f ON d.Flyrutenummer = f.Flyrutenummer
        WHERE d.AnkomstFlyplass = ? AND f.Ukedagskode LIKE '%' || ? || '%'
        GROUP BY d.Flyrutenummer, d.PlanlagtAnkomsttid
        ORDER BY d.PlanlagtAnkomsttid;
        """
        tidstype = "Ankomsttid"

    cursor.execute(query, (flyplass, str(ukedag)))
    resultater = cursor.fetchall()
    conn.close()

    if resultater:
        print("\nFlyruter funnet:")
        for rad in resultater:
            print(f"({rad[0]}, {tidstype}: {rad[1]}, {rad[2]})")
    else:
        print("Ingen flyruter funnet for dine valg.")


flyplass = input("Skriv inn flyplasskode [BOO, BGO, OSL, SVG, TRD]: ").upper()
ukedag = int(input("Skriv inn ukedag som tall [1-7]: "))
retning = input("Skriv inn retning [avgang/ankomst]: ").lower()

finn_flyruter(flyplass, ukedag, retning)
