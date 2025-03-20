#Det skal lages et Pytonprogram (med bruk av SQL) som lar brukeren velge en flyvning (altså en flyrute på en bestemt dato) og som finner ledige seter på hver delflyvning. Du trenger ikke legge inn bestilling, men kunne finne mulige seter til en tur.

import sqlite3

def get_flight(conn, flyrutenummer, dato):
    cur = conn.cursor()
    cur.execute("""
        SELECT Løpenummer, Flyrutenummer, Dato 
        FROM Flyvning 
        WHERE Flyrutenummer = ? AND Dato = ?
    """, (flyrutenummer, dato))
    return cur.fetchall()

def get_flytype_for_route(conn, flyrutenummer):
    cur = conn.cursor()
    cur.execute("""
        SELECT FlytypeNavn 
        FROM Flyrute 
        WHERE Flyrutenummer = ?
    """, (flyrutenummer,))
    result = cur.fetchone()
    return result[0] if result else None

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
        # Bokstav-strengen inneholder alle setebokstaver for denne raden (f.eks. "ABCDEF")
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
    # Forutsetter at databasen heter flydb.sqlite og ligger i samme mappe som skriptet
    db_file = "flydb.sqlite"
    conn = sqlite3.connect(db_file)
    
    # Brukerinndata for å velge flyvning
    flyrutenummer = input("Oppgi flyrutenummer: ").strip()
    dato = input("Oppgi dato (YYYY-MM-DD): ").strip()
    
    flights = get_flight(conn, flyrutenummer, dato)
    if not flights:
        print("Ingen flyvning funnet for gitt flyrutenummer og dato.")
        return
    
    # Hvis flere flyvninger finnes, lar vi brukeren velge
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
    
    # Hent flytype for ruten
    flytype = get_flytype_for_route(conn, flyrutenummer)
    if not flytype:
        print("Ingen flytype funnet for flyrutenummer.")
        return
    
    # Hent setekonfigurasjon for den aktuelle flytypen
    config = get_seat_configuration(conn, flytype)
    print(f"\nSetekonfigurasjon for flytype {flytype}:")
    for rad, seats in sorted(config.items()):
        print(f"Rad {rad}: {', '.join(seats)}")
    
    # Hent alle delflyvninger for den valgte flyvningen
    delflyvninger = get_delflyvninger(conn, flyrutenummer, løpenummer)
    if not delflyvninger:
        print("Ingen delflyvninger funnet for denne flyvningen.")
        return

    # For hver delflyvning: finn reserverte og dermed ledige seter
    for delf in delflyvninger:
        nummer = delf[0]
        print(f"\nDelflyvning Nummer {nummer}:")
        reserved = get_reserved_seats(conn, flyrutenummer, løpenummer, nummer)
        available = find_available_seats(config, reserved)
        if available:
            for rad in sorted(available.keys()):
                ledige = available[rad]
                print(f"Rad {rad}: Ledige seter: {', '.join(ledige)}")
        else:
            print("Ingen ledige seter funnet for denne delflyvningen.")
    
    conn.close()

if __name__ == "__main__":
    main()
