DELETE FROM Billettkjøp;
DELETE FROM Kunde;
DELETE FROM Billett;

INSERT INTO Kunde (KundeID, Navn, TelefonNr, Epost, Nasjonalitet) VALUES
(100, 'Turi Skogen', '90909090', 'turiskogen@mail.com', 'Norsk');

INSERT INTO Billettkjøp (Referansenummer, Totalsum, KundeID) VALUES
(1, 50000, 100);

INSERT INTO Billett (Billettnummer, Referansenummer, Type, Rad, Bokstav, Nummer, Løpenummer, Flyrutenummer) VALUES
(1, 1, 'Økonomi', 10, 'A', 1, 1, 'WF1302'),
(2, 1, 'Økonomi', 11, 'A', 1, 1, 'WF1302'),
(3, 1, 'Økonomi', 12, 'A', 1, 1, 'WF1302'),
(4, 1, 'Økonomi', 13, 'A', 1, 1, 'WF1302'),
(5, 1, 'Økonomi', 14, 'A', 1, 1, 'WF1302'),
(6, 1, 'Økonomi', 15, 'A', 1, 1, 'WF1302'),
(7, 1, 'Økonomi', 16, 'A', 1, 1, 'WF1302'),
(8, 1, 'Økonomi', 17, 'A', 1, 1, 'WF1302'),
(9, 1, 'Økonomi', 18, 'A', 1, 1, 'WF1302'),
(10, 1, 'Økonomi', 19, 'A', 1, 1, 'WF1302');
