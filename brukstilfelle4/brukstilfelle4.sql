DELETE

INSERT INTO FlyvningsStatus (Status, Flyrutenummer, Løpenummer) VALUES 
('Planned', 'WF1302', 1);
('Planned', 'WF1302', 1);
('Planned', 'WF1302', 1);

INSERT INTO Flyvning (Løpenummer, Flyrutenummer, Dato, RegistreringsNr, Status) VALUES 
(1, 'WF1302', '2025-04-01', NULL, Planned);
(1, 'WF1302', '2025-04-01', NULL, Planned);
(1, 'WF1302', '2025-04-01', NULL, Planned);

INSERT INTO Delflyrute (Flyrutenummer, Nummer, PlanlagtAnkomsttid, PlanlagtAvgangstid, AvgangsFlyplass, AnkomstFlyplass) VALUES 
('WF1302', 1, '07:35:00', '08:40:00', 'Bodø', 'Trondheim');
('WF1302', 1, '07:35:00', '08:40:00', 'Bodø', 'Trondheim');
('WF1302', 1, '07:35:00', '08:40:00', 'Bodø', 'Trondheim');

INSERT INTO Økonomi (Type, Nummer, Flyrutenummer, Løpenummer, Pris) VALUES 
('Økonomi', 1, 'WF1302', 1, 899);
('Økonomi', 1, 'WF1302', 1, 899);
('Økonomi', 1, 'WF1302', 1, 899);

INSERT INTO Premium (Type, Nummer, Løpenummer, Flyrutenummer, Pris, TidOpprettet) VALUES 
('Premium', 1, 1, 'WF1302', 2018, '2025-04-01 06:00:00');
('Premium', 1, 1, 'WF1302', 2018, '2025-04-01 06:00:00');
('Premium', 1, 1, 'WF1302', 2018, '2025-04-01 06:00:00');

INSERT INTO Budsjett (BillettprisID, Nummer, Løpenummer, Flyrutenummer, Pris, TidOpprettet, Type) VALUES 
(1, 1, 1, 'WF1302', 599, '2025-04-01 06:00:00', 'Budsjett');
(1, 1, 1, 'WF1302', 599, '2025-04-01 06:00:00', 'Budsjett');
(1, 1, 1, 'WF1302', 599, '2025-04-01 06:00:00', 'Budsjett');