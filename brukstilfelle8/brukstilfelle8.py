import sqlite3

def hent_setekonfigurasjon(conn, flytype):
    """
    Henter alle setene for en gitt flytype ved å slå opp radnummer og bokstav(er).
    Bokstav-kolonnen inneholder en streng med setebokstaver (f.eks. "ABCDEF"),
    og vi lager en liste med individuelle seteidentifikatorer.
    """
    cur = conn.cursor()
    cur.execute("SELECT Radnummer, Bokstav FROM Setekonfigurasjon WHERE FlytypeNavn = ?", (flytype,))
    rader = cur.fetchall()
    alle_seter = []
    for radnummer, bokstaver in rader:
        # Lag et sete for hver bokstav i konfigurasjonen
        for bokstav in bokstaver:
            alle_seter.append((radnummer, bokstav))
    return alle_seter

def hent_reserverte_seter_for_segment(conn, flyrutenummer, løpenummer, segment_nummer):
    """
    Henter de setene som er reservert (Status = 'tatt') for et spesifikt segment av flyvningen.
    Her gjøres en join mellom Setereservasjon og Billett for å filtrere på riktig Løpenummer, Flyrutenummer og segment (Nummer).
    """
    cur = conn.cursor()
    query = """
    SELECT s.Rad, s.Bokstav
    FROM Setereservasjon s
    JOIN Billett b ON s.Billettnummer = b.Billettnummer AND s.Referansenummer = b.Referansenummer
    WHERE b.Løpenummer = ? AND b.Flyrutenummer = ? AND b.Nummer = ? AND s.Status = 'tatt'
    """
    cur.execute(query, (løpenummer, flyrutenummer, segment_nummer))
    return set(cur.fetchall())

def main():
    # Koble til SQLite-databasen (pass på at filen "flydb.sqlite" eksisterer og har riktig skjema)
    conn = sqlite3.connect("flydb.sqlite")
    cur = conn.cursor()
    
    # Hent alle flyvninger fra tabellen Flyvning
    cur.execute("SELECT Løpenummer, Flyrutenummer, Dato FROM Flyvning")
    flyvninger = cur.fetchall()
    if not flyvninger:
        print("Ingen flyvninger tilgjengelig.")
        return

    # Skriv ut en nummerert liste over flyvninger
    print("Tilgjengelige flyvninger:")
    for idx, flight in enumerate(flyvninger, start=1):
        løpenummer, flyrutenummer, dato = flight
        print(f"{idx}. Flyrute: {flyrutenummer}, Dato: {dato} (Løpenummer: {løpenummer})")
    
    # La brukeren velge en flyvning
    valg = input("Velg ønsket flyvning ved å skrive inn tallet: ")
    try:
        valgt_index = int(valg)
        if valgt_index < 1 or valgt_index > len(flyvninger):
            print("Ugyldig valg.")
            return
    except ValueError:
        print("Du må skrive inn et gyldig tall.")
        return

    valgt_flyvning = flyvninger[valgt_index - 1]
    løpenummer, flyrutenummer, dato = valgt_flyvning

    # Hent Registreringsnummer for den valgte flyvningen
    cur.execute("SELECT Registreringsnummer FROM Flyvning WHERE Løpenummer = ? AND Flyrutenummer = ? AND Dato = ?", 
                (løpenummer, flyrutenummer, dato))
    res = cur.fetchone()
    if not res:
        print(f"Ingen flyvning funnet for flyrute {flyrutenummer} på dato {dato}.")
        return
    registreringsnummer = res[0]

    # Finn flytypen basert på registreringsnummeret
    cur.execute("SELECT FlytypeNavn FROM Fly WHERE Registreringsnummer = ?", (registreringsnummer,))
    res = cur.fetchone()
    if not res:
        print(f"Ingen flytype funnet for fly med registreringsnummer {registreringsnummer}.")
        return
    flytype = res[0]

    # Hent full setekonfigurasjon for flytypen
    alle_seter = hent_setekonfigurasjon(conn, flytype)
    if not alle_seter:
        print(f"Ingen setekonfigurasjon funnet for flytype {flytype}.")
        return

    # Hent alle delflyvninger for den valgte flyvningen
    cur.execute("SELECT Nummer, PlanlagtAvgangstid, PlanlagtAnkomsttid FROM Delflyvning WHERE Flyrutenummer = ? AND Løpenummer = ?",
                (flyrutenummer, løpenummer))
    segmenter = cur.fetchall()
    if not segmenter:
        print("Ingen delflyvninger funnet for denne flyvningen.")
        return

    print(f"\nLedige seter for flyvningen {flyrutenummer} på {dato}:")
    # Dersom det finnes flere delflyvninger, vis kun setene for de med segmentnummer > 1.
    if len(segmenter) > 1:
        for segment in segmenter:
            segment_nummer, planlagt_avgang, planlagt_ankomst = segment
            print(f"\nDelflyvning nummer {segment_nummer} (Avgang: {planlagt_avgang}, Ankomst: {planlagt_ankomst}):")
            if segment_nummer == 1:
                print("  (Setereservasjon for denne delflyvningen vises ikke)")
            else:
                reserverte = hent_reserverte_seter_for_segment(conn, flyrutenummer, løpenummer, segment_nummer)
                ledige = [sete for sete in alle_seter if sete not in reserverte]
                if ledige:
                    for rad, sete in ledige:
                        print(f"  Rad {rad}, sete {sete}")
                else:
                    print("  Ingen ledige seter.")
            print("-" * 40)
    else:
        # Om det bare er én delflyvning, vis ledige seter for denne
        segment_nummer, planlagt_avgang, planlagt_ankomst = segmenter[0]
        reserverte = hent_reserverte_seter_for_segment(conn, flyrutenummer, løpenummer, segment_nummer)
        ledige = [sete for sete in alle_seter if sete not in reserverte]
        print(f"\nDelflyvning nummer {segment_nummer} (Avgang: {planlagt_avgang}, Ankomst: {planlagt_ankomst}):")
        if ledige:
            for rad, sete in ledige:
                print(f"  Rad {rad}, sete {sete}")
        else:
            print("  Ingen ledige seter.")
        print("-" * 40)

    conn.close()

if __name__ == "__main__":
    main()
