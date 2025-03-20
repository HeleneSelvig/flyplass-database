import sqlite3
import datetime

def connect_to_db():
    """Koble til SQLite-databasen."""
    conn = sqlite3.connect('flydb.sqlite')
    conn.row_factory = sqlite3.Row  # Dette gir tilgang til kolonner via navn
    return conn

def get_available_flights(conn):
    """Hent alle planlagte flyvninger med detaljer."""
    cursor = conn.cursor()
    
    query = """
    SELECT f.Løpenummer, f.Flyrutenummer, f.Dato, fl.Navn AS FlyselskapNavn, 
           ft.FlytypeNavn, ft.AntallSeter
    FROM Flyvning f
    JOIN Flyrute fr ON f.Flyrutenummer = fr.Flyrutenummer
    JOIN Flyselskap fl ON fr.Flyselskapskode = fl.Flyselskapskode
    JOIN Flytype ft ON fr.FlytypeNavn = ft.FlytypeNavn
    WHERE f.Status = 'Planned'
    ORDER BY f.Dato
    """
    
    cursor.execute(query)
    return cursor.fetchall()

def get_available_seats(conn, flight_number, flight_id):
    """Hent ledige seter for en bestemt flyvning."""
    cursor = conn.cursor()
    
    # Hent flytypen for denne flyvningen
    aircraft_query = """
    SELECT fr.FlytypeNavn
    FROM Flyvning f
    JOIN Flyrute fr ON f.Flyrutenummer = fr.Flyrutenummer
    WHERE f.Flyrutenummer = ? AND f.Løpenummer = ?
    """
    cursor.execute(aircraft_query, (flight_number, flight_id))
    result = cursor.fetchone()
    
    if not result:
        return []
        
    aircraft_type = result['FlytypeNavn']
    
    # Hent alle seter for denne flytypen
    seats_query = """
    SELECT sc.Radnummer, sc.Bokstav, sc.Nødutgang
    FROM Setekonfigurasjon sc
    WHERE sc.FlytypeNavn = ?
    ORDER BY sc.Radnummer, sc.Bokstav
    """
    cursor.execute(seats_query, (aircraft_type,))
    all_seats = cursor.fetchall()
    
    # Hent reserverte seter for denne flyvningen
    reserved_query = """
    SELECT sr.Rad, sr.Bokstav
    FROM Setereservasjon sr
    JOIN Billett b ON sr.Billettnummer = b.Billettnummer AND sr.Referansenummer = b.Referansenummer
    WHERE b.Flyrutenummer = ? AND b.Løpenummer = ? AND sr.Status = 'tatt'
    """
    cursor.execute(reserved_query, (flight_number, flight_id))
    reserved_seats = {(row['Rad'], row['Bokstav']) for row in cursor.fetchall()}
    
    # Behandle seter for å formatere dem pent
    available_seats = []
    for seat in all_seats:
        row = seat['Radnummer']
        col = seat['Bokstav']
        is_exit = seat['Nødutgang'] == 'TRUE'
        is_reserved = (row, col) in reserved_seats
        
        if not is_reserved:
            seat_info = {
                'Rad': row,
                'Sete': col,
                'Nødutgang': 'Ja' if is_exit else 'Nei'
            }
            available_seats.append(seat_info)
    
    return available_seats

def main():
    try:
        conn = connect_to_db()
        print("Velkommen til Fly-sete-finneren")
        print("================================")
        
        # Vis tilgjengelige flyvninger
        print("\nTilgjengelige flyvninger:")
        flights = get_available_flights(conn)
        
        if not flights:
            print("Ingen flyvninger tilgjengelig.")
            return
        
        # Vis flyvninger
        for i, flight in enumerate(flights, 1):
            date_obj = datetime.datetime.strptime(flight['Dato'], '%Y-%m-%d').date()
            formatted_date = date_obj.strftime('%d.%m.%Y')
            
            print(f"{i}. Flyrutenummer: {flight['Flyrutenummer']}, Dato: {formatted_date}, "
                  f"Flyselskap: {flight['FlyselskapNavn']}, Flytype: {flight['FlytypeNavn']}")
        
        # La brukeren velge flyvning
        while True:
            try:
                flight_choice = int(input("\nVelg en flyvning (nummer): "))
                if 1 <= flight_choice <= len(flights):
                    break
                else:
                    print(f"Vennligst velg et tall mellom 1 og {len(flights)}")
            except ValueError:
                print("Vennligst skriv inn et tall")
        
        selected_flight = flights[flight_choice - 1]
        flight_number = selected_flight['Flyrutenummer']
        flight_id = selected_flight['Løpenummer']
        
        # Vis flyvningsinformasjon
        print(f"\nDu har valgt flyvning {flight_number} den {selected_flight['Dato']}")
        print(f"Flyselskap: {selected_flight['FlyselskapNavn']}")
        print(f"Flytype: {selected_flight['FlytypeNavn']}")
        
        # Vis ledige seter
        print("\nSøker etter ledige seter...")
        seats = get_available_seats(conn, flight_number, flight_id)
        
        if not seats:
            print("Ingen ledige seter funnet for denne flyvningen.")
        else:
            print(f"\nLedige seter for flyvning {flight_number}:")
            
            # Organiser seter etter rad
            rows = {}
            for seat in seats:
                row = seat['Rad']
                if row not in rows:
                    rows[row] = []
                rows[row].append(seat)
            
            # Vis seter etter rad
            for row in sorted(rows.keys()):
                row_seats = rows[row]
                # Sorter seter etter setebokstav
                row_seats.sort(key=lambda s: s['Sete'])
                
                # Formater rad for visning
                seat_info = f"Rad {row}: "
                seat_info += ", ".join([f"{s['Sete']}" + (" (Nødutgang)" if s['Nødutgang'] == 'Ja' else "") for s in row_seats])
                print(seat_info)
            
            print(f"\nTotalt {len(seats)} ledige seter funnet.")
    
    except sqlite3.Error as e:
        print(f"Databasefeil: {e}")
    except Exception as e:
        print(f"Feil: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    main()