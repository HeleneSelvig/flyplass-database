DELETE FROM Flyrute;
DELETE FROM Delflyrute;
DELETE FROM Budsjett;
DELETE FROM Økonomi;
DELETE FROM Premium;

INSERT INTO Flyrute (Flyrutenummer, Ukedagskode, Oppstartsdato, Sluttdato, Flyselskapskode, FlytypeNavn) VALUES
('WF1311', 12345, NULL, NULL, 'WF', 'Dash-8 100'),
('WF1302', 12345, NULL, NULL, 'WF', 'Dash-8 100'),
('DY753', 1234567, NULL, NULL, 'DY', 'Boeing 737 800'),
('SK332', 1234567, NULL, NULL, 'SK', 'Airbus a320neo'),
('SK888', 12345, NULL, NULL, 'SK', 'Airbus a320neo');

INSERT INTO Delflyrute (Flyrutenummer, Nummer, PlanlagtAvgangstid, PlanlagtAnkomsttid, AvgangsFlyplass, AnkomstFlyplass) VALUES
('WF1311', 1, '15:15', '16:20', 'TRD', 'BOO'),
('WF1302', 1, '07:35', '08:40', 'BOO', 'TRD'),
('DY753', 1, '10:20', '11:15', 'TRD', 'OSL'),
('SK332', 1, '08:00', '09:05', 'OSL', 'TRD'),
('SK888', 1, '10:00', '12:10', 'TRD', 'SVG'),
('SK888', 2, '10:00', '11:10', 'TRD', 'BGO'),
('SK888', 3, '11:40', '12:10', 'BGO', 'SVG');

INSERT INTO Budsjett (Type, Nummer, Flyrutenummer, Pris) VALUES
('Budsjett', 1, 'WF1311', 599),
('Budsjett', 1, 'WF1302', 599),
('Budsjett', 1, 'DY753', 500),
('Budsjett', 1, 'SK332', 500),
('Budsjett', 1, 'SK888', 1000),
('Budsjett', 2, 'SK888', 800),
('Budsjett', 3, 'SK888', 350);

INSERT INTO Økonomi (Type, Nummer, Flyrutenummer, Pris) VALUES
('Økonomi', 1, 'WF1311', 899),
('Økonomi', 1, 'WF1302', 899),
('Økonomi', 1, 'DY753', 1000),
('Økonomi', 1, 'SK332', 1000),
('Økonomi', 1, 'SK888', 1700),
('Økonomi', 2, 'SK888', 1500),
('Økonomi', 3, 'SK888', 700);

INSERT INTO Premium (Type, Nummer, Flyrutenummer, Pris) VALUES
('Premium', 1, 'WF1311', 2018),
('Premium', 1, 'WF1302', 2018),
('Premium', 1, 'DY753', 1500),
('Premium', 1, 'SK332', 1500),
('Premium', 1, 'SK888', 2200),
('Premium', 2, 'SK888', 2000),
('Premium', 3, 'SK888', 1000);
