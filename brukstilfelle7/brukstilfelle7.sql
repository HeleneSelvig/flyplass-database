DELETE FROM Billettkjøp;
DELETE FROM Kunde;
DELETE FROM Billett;

INSERT INTO Kunde (KundeID, Navn, TelefonNr, Epost, Nasjonalitet) VALUES
(100, 'Turi Skogen', '90909090', 'turiskogen@mail.com', 'Norsk');

INSERT INTO Billettkjøp (Referansenummer, Totalsum, KundeID) VALUES
(1, 8990, 100);

INSERT INTO Billett (Billettnummer, Referansenummer, Type, Rad, Bokstav, Nummer, Løpenummer, Flyrutenummer) VALUES
(2, 1, 'Økonomi', 1, 'C', 1, '1', 'WF1302'),
(3, 1, 'Økonomi', 2, 'A', 1, '1', 'WF1302'),
(4, 1, 'Økonomi', 3, 'A', 1, '1', 'WF1302'),
(5, 1, 'Økonomi', 4, 'A', 1, '1', 'WF1302'),
(6, 1, 'Økonomi', 5, 'A', 1, '1', 'WF1302'),
(7, 1, 'Økonomi', 6, 'A', 1, '1', 'WF1302'),
(8, 1, 'Økonomi', 7, 'A', 1, '1', 'WF1302'),
(9, 1, 'Økonomi', 8, 'A', 1, '1', 'WF1302'),
(10, 1, 'Økonomi', 9, 'A', 1, '1', 'WF1302'),
(1, 1, 'Økonomi', 10, 'A', 1, '1', 'WF1302');