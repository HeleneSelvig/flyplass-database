DELETE FROM Billettkjøp;
DELETE FROM Kunde;
DELETE FROM Billett;

INSERT INTO Kunde (KundeID, Navn, TelefonNr, Epost, Nasjonalitet) VALUES
(100, 'Turi Skogen', '90909090', 'turiskogen@mail.com', 'Norsk');

INSERT INTO Billettkjøp (Referansenummer, Totalsum, KundeID) VALUES
(1, 899, 100),
(2, 899, 100),
(3, 899, 100),
(4, 899, 100),
(5, 899, 100),
(6, 899, 100),
(7, 899, 100),
(8, 899, 100),
(9, 899, 100),
(10, 899, 100);


INSERT INTO Billett (Billettnummer, Referansenummer, Type, Rad, Bokstav, Nummer, Løpenummer, Flyrutenummer) VALUES
(1, 1, 'Økonomi', 10, 'A', 1, '1', 'WF1302'),
(2, 2, 'Økonomi', 1, 'C', 1, '1', 'WF1302'),
(3, 3, 'Økonomi', 2, 'A', 1, '1', 'WF1302'),
(4, 4, 'Økonomi', 3, 'B', 1, '1', 'WF1302'),
(5, 5, 'Økonomi', 4, 'A', 1, '1', 'WF1302'),
(6, 6, 'Økonomi', 5, 'C', 1, '1', 'WF1302'),
(7, 7, 'Økonomi', 6, 'A', 1, '1', 'WF1302'),
(8, 8, 'Økonomi', 7, 'D', 1, '1', 'WF1302'),
(9, 9, 'Økonomi', 8, 'D', 1, '1', 'WF1302'),
(10, 10, 'Økonomi', 9, 'A', 1, '1', 'WF1302');
