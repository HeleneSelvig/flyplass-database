DELETE FROM Flyvning;
DELETE FROM FlyvningsStatus;

INSERT INTO Flyvning (Løpenummer, Flyrutenummer, Dato, Registreringsnummer, Status) VALUES 
('1', 'WF1302', '2025-04-01', NULL, 'Planned'),
('2', 'DY753', '2025-04-01', NULL, 'Planned'),
('3', 'SK888', '2025-04-01', NULL, 'Planned');

INSERT INTO FlyvningsStatus (Status, Flyrutenummer, Løpenummer) VALUES 
('Planned', 'WF1302', '1'),
('Planned', 'DY753', '2'),
('Planned', 'SK888', '3');

INSERT INTO Delflyvning (Flyrutenummer, Løpenummer, Nummer, FaktiskAvgangstid, FaktiskAnkomsttid, FraFlyplass, TilFlyplass) VALUES
('WF1302', '1', 1, NULL, NULL, 'BOO', 'TRD'),
('DY753', '2', 1, NULL, NULL, 'TRD', 'OSL'),
('SK888', '3', 1, NULL, NULL, 'TRD', 'SVG'),
('SK888', '3', 2, NULL, NULL, 'TRD', 'BGO'),
('SK888', '3', 3, NULL, NULL, 'BGO', 'SVG');
