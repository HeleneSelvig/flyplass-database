import sqlite3

def hent_flyvning(conn, flyrutenummer, dato):
    cur = conn.cursor()
    cur.execute("""
        SELECT Løpenummer, Flyrutenummer, Dato 
        FROM Flyvning 
        WHERE Flyrutenummer = ? AND Dato = ?
    """, (flyrutenummer, dato))
    return cur.fetchall()

def hent_flytype_for_flyrute(conn, flyrutenummer):
    cur = conn.cursor()
    cur.execute("""
        SELECT FlytypeNavn 
        FROM Flyrute 
        WHERE Flyrutenummer = ?
    """, (flyrutenummer,))
    result = cur.fetchone()
    return result[0] if result else None

def hent_delflyvninger(conn, flyrutenummer, løpenummer):
    cur = conn.cursor()
    cur.execute("""
        SELECT Nummer, FaktiskAvgangstid, FaktiskAnkomsttid, FraFlyplass, TilFlyplass 
        FROM Delflyvning 
        WHERE Flyrutenummer = ? AND Løpenummer = ?
    """, (flyrutenummer, løpenummer))
    return cur.fetchall()

def hent_reserverte_seter(conn, flyrutenummer, løpenummer, nummer):
    cur = conn.cursor()
    cur.execute("""
        SELECT Rad, Bokstav 
        FROM Billett 
        WHERE Flyrutenummer = ? AND Løpenummer = ? AND Nummer = ?
    """, (flyrutenummer, løpenummer, nummer))
    return set(cur.fetchall())

def hent_setekonfigurasjon(conn, flytype):
    cur = conn.cursor()
    cur.execute("""
        SELECT Radnummer, Bokstav 
        FROM Setekonfigurasjon 
        WHERE FlytypeNavn = ?
    """, (flytype,))
    config = {}
    for radnummer, bokstav in cur.fetchall():
        config[radnummer] = list(bokstav)
    return config

def finn_ledige_seter(config, reserved):
    available = {}
    for rad, seats in config.items():
        for seat in seats:
            if (rad, seat) not in reserved:
                available.setdefault(rad, []).append(seat)
    return available

def main():
    db_file = "flydb.sqlite"
    conn = sqlite3.connect(db_file)
    
    flyrutenummer = input("Oppgi flyrutenummer: ").strip()
    dato = input("Oppgi dato (YYYY-MM-DD): ").strip()
    
    flyvninger = hent_flyvning(conn, flyrutenummer, dato)
    if not flyvninger:
        print("Ingen flyvning funnet for dette flyrutenummeret og dato")
        return
    
    if len(flyvninger) > 1:
        print("Flere flyvninger funnet:")
        for i, flyvning in enumerate(flyvninger, start=1):
            print(f"{i}: Løpenummer: {flyvning[0]}, Dato: {flyvning[2]}")
        valg = int(input("Velg flyvning (angi nummer): "))
        valgt_flyvning = flyvninger[valg - 1]
    else:
        valgt_flyvning = flyvninger[0]
    
    løpenummer = valgt_flyvning[0]
    flyrutenummer = valgt_flyvning[1]
    
    flytype = hent_flytype_for_flyrute(conn, flyrutenummer)
    if not flytype:
        print("Ingen flytype funnet for flyrutenummer")
        return
    
    config = hent_setekonfigurasjon(conn, flytype)
    print(f"\nSetekonfigurasjon for flytype {flytype}:")
    for rad, seter in sorted(config.items()):
        print(f"Rad {rad}: {', '.join(seter)}")
    
    # Hent alle delflyvninger for den valgte flyvningen
    delflyvninger = hent_delflyvninger(conn, flyrutenummer, løpenummer)
    if not delflyvninger:
        print("Ingen delflyvninger funnet for denne flyvningen.")
        return

    for delflyvning in delflyvninger:
        nummer = delflyvning[0]
        print(f"\nDelflyvning nummer {nummer}:")
        reserverte = hent_reserverte_seter(conn, flyrutenummer, løpenummer, nummer)
        ledige = finn_ledige_seter(config, reserverte)
        if ledige:
            for rad in sorted(ledige.keys()):
                ledigeseter = ledige[rad]
                print(f"Rad {rad}: Ledige seter: {', '.join(ledigeseter)}")
        else:
            print("Ingen ledige seter funnet for denne delflyvningen")
    
    conn.close()

if __name__ == "__main__":
    main()
