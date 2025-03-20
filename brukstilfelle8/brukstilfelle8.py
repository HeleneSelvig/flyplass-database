import sqlite3


def hent_flyvning(conn, flyrutenummer, dato):
    cur = conn.cursor()
    cur.execute("""
        SELECT Løpenummer, Flyrutenummer, Dato 
        FROM Flyvning 
        WHERE Flyrutenummer = ? AND Dato = ?
    """, (flyrutenummer, dato))
    return cur.fetchall()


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
    ledig = {}
    for rad, seter in config.items():
        for sete in seter:
            if (rad, sete) not in reserved:
                ledig.setdefault(rad, []).append(sete)
    return ledig


def main():
    db_file = "flydb.sqlite"
    conn = sqlite3.connect(db_file)

    flyrutenummer = input("Oppgi flyrutenummer: ").strip()
    dato = input("Oppgi dato (YYYY-MM-DD): ").strip()

    flyvninger = hent_flyvning(conn, flyrutenummer, dato)
    if not flyvninger:
        print("Ingen flyvning funnet for gitt flyrutenummer og dato.")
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

    delflyvninger = hent_delflyvninger(conn, flyrutenummer, løpenummer)
    if not delflyvninger:
        print("Ingen delflyvninger funnet for denne flyvningen.")
        return

    cur = conn.cursor()
    cur.execute("""
        SELECT FlytypeNavn 
        FROM Flyrute 
        WHERE Flyrutenummer = ?
    """, (flyrutenummer,))
    result = cur.fetchone()
    flytype = result[0] if result else None
    if not flytype:
        print("Ingen flytype funnet for flyrutenummer.")
        return

    config = hent_setekonfigurasjon(conn, flytype)

    flere_delflyvninger = len(delflyvninger) > 1

    for delflyvning in delflyvninger:
        nummer = delflyvning[0]
        if flere_delflyvninger and nummer == 1:
            continue

        if not flere_delflyvninger:
            print("\nLedige seter for flyvningen:")
        else:
            print(f"\nLedige seter for delflyvning nummer {nummer-1}:")

        reservert = hent_reserverte_seter(
            conn, flyrutenummer, løpenummer, nummer)
        ledig = finn_ledige_seter(config, reservert)
        if ledig:
            for rad in sorted(ledig.keys()):
                ledigeseter = ledig[rad]
                print(f"Rad {rad}: {', '.join(ledigeseter)}")
        else:
            print("Ingen ledige seter funnet for denne delflyvningen.")

    conn.close()


if __name__ == "__main__":
    main()
