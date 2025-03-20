import sqlite3

def get_flight(conn, flyrutenummer, dato):
    cur = conn.cursor()
    cur.execute("""
        SELECT Løpenummer, Flyrutenummer, Dato 
        FROM Flyvning 
        WHERE Flyrutenummer = ? AND Dato = ?
    """, (flyrutenummer, dato))
    return cur.fetchall()

def get_delflyvninger(conn, flyrutenummer, løpenummer):
    cur = conn.cursor()
    cur.execute("""
        SELECT Nummer, FaktiskAvgangstid, FaktiskAnkomsttid, FraFlyplass, TilFlyplass 
        FROM Delflyvning 
        WHERE Flyrutenummer = ? AND Løpenummer = ?
    """, (flyrutenummer, løpenummer))
    return cur.fetchall()

def get_reserved_seats(conn, flyrutenummer, løpenummer, nummer):
    cur = conn.cursor()
    cur.execute("""
        SELECT Rad, Bokstav 
        FROM Billett 
        WHERE Flyrutenummer = ? AND Løpenummer = ? AND Nummer = ?
    """, (flyrutenummer, løpenummer, nummer))
    return set(cur.fetchall())

def get_seat_configuration(conn, flytype):
    cur = conn.cursor()
    cur.execute("""
        SELECT Radnummer, Bokstav 
        FROM Setekonfigurasjon 
        WHERE FlytypeNavn = ?
    """, (flytype,))
    config = {}
    for radnummer, bokstav in cur.fetchall():
        # Bokstav-strengen angir setene i denne raden (f.eks. "ABCDEF")
        config[radnummer] = list(bokstav)
    return config

def find_available_seats(config, reserved):
    available = {}
    for rad, seats in config.items():
        for seat in seats:
            if (rad, seat) not in reserved:
                available.setdefault(rad, []).append(seat)
    return available

def main():
    db_file = "flydb.sqlite"
    conn = sqlite3.connect(db_file)
    
    # Be brukeren oppgi flyrutenummer og dato
    flyrutenummer = input("Oppgi flyrutenummer: ").strip()
    dato = input("Oppgi dato (YYYY-MM-DD): ").strip()
    
    flights = get_flight(conn, flyrutenummer, dato)
    if not flights:
        print("Ingen flyvning funnet for gitt flyrutenummer og dato.")
        return
    
    if len(flights) > 1:
        print("Flere flyvninger funnet:")
        for i, flight in enumerate(flights, start=1):
            print(f"{i}: Løpenummer: {flight[0]}, Dato: {flight[2]}")
        valg = int(input("Velg flyvning (angi nummer): "))
        selected_flight = flights[valg - 1]
    else:
        selected_flight = flights[0]
    
    løpenummer = selected_flight[0]
    flyrutenummer = selected_flight[1]
    
    delflyvninger = get_delflyvninger(conn, flyrutenummer, løpenummer)
    if not delflyvninger:
        print("Ingen delflyvninger funnet for denne flyvningen.")
        return

    # Hent flytype (brukes for å hente setekonfigurasjonen)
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

    # Hent setekonfigurasjon (brukes for å sammenligne med reserverte seter)
    config = get_seat_configuration(conn, flytype)

    # Dersom flyruten har flere enn én delflyvning,
    # skal delflyvningen med Nummer == 1 ikke vises.
    multiple_subflights = len(delflyvninger) > 1

    for delf in delflyvninger:
        nummer = delf[0]
        # Hopp over delflyvning med nummer 1 hvis det finnes flere delflyvninger
        if multiple_subflights and nummer == 1:
            continue
        
        if not multiple_subflights:
            print("\nLedige seter for flyvningen:")
        else:
            print(f"\nLedige seter for delflyvning nummer {nummer-1}:")
            
        reserved = get_reserved_seats(conn, flyrutenummer, løpenummer, nummer)
        available = find_available_seats(config, reserved)
        if available:
            for rad in sorted(available.keys()):
                ledige = available[rad]
                print(f"Rad {rad}: {', '.join(ledige)}")
        else:
            print("Ingen ledige seter funnet for denne delflyvningen.")
    
    conn.close()

if __name__ == "__main__":
    main()
