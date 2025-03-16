DELETE FROM Flyselskap;
DELETE FROM Flytype;
DELETE FROM Fly;

INSERT INTO Flyselskap (Flyselskapskode, Navn) VALUES
('DY', 'Norwegian'),
('SK', 'SAS'),
('WF', 'Widerøe');

INSERT INTO Flytype (FlytypeNavn, Produsentnavn, ProduksjonsStart, ProduksjonsSlutt, AntallSeter) VALUES
('Boeing 737 800', 'The Boeing Company', 1997, 2020, 186),
('Airbus a320neo', 'Airbus Group', 2016, NULL, 180),
('Dash-8 100', 'De Havilland Canada', 1984, 2005, 38);

INSERT INTO Fly (Registreringsnummer, Serienummer, Navn, Driftsår, FlytypeNavn, Flyselskapskode, Flyprodusent) VALUES
('LN-ENU', 42069, NULL, 2015, 'Boeing 737 800', 'DY', 'The Boeing Company'),
('LN-ENR', 42093, 'Jan Bålsrud', 2018, 'Boeing 737 800', 'DY', 'The Boeing Company'),
('LN-NIQ', 39403, 'Max Manus', 2011, 'Boeing 737 800', 'DY', 'The Boeing Company'),
('LN-ENS', 42281, NULL, 2017, 'Boeing 737 800', 'DY', 'The Boeing Company'),
('SE-RUB', 9518, 'Birger Viking', 2020, 'Airbus a320neo', 'SK', 'Airbus Group'),
('SE-DIR', 11421, 'Nora Viking', 2023, 'Airbus a320neo', 'SK', 'Airbus Group'),
('SE-RUP', 12066, 'Ragnhild Viking', 2024, 'Airbus a320neo', 'SK', 'Airbus Group'),
('SE-RZE', 12166, 'Ebbe Viking', 2024, 'Airbus a320neo', 'SK', 'Airbus Group'),
('LN-WIH', 383, 'Oslo', 1994, 'Dash-8 100', 'WF', 'De Havilland Canada'),
('LN-WIA', 359, 'Nordland', 1993, 'Dash-8 100', 'WF', 'De Havilland Canada'),
('LN-WIL', 298, 'Narvik', 1995, 'Dash-8 100', 'WF', 'De Havilland Canada');