DELETE FROM Flyrute;

INSERT INTO Flyrute (Flyrutenummer, Ukedagskode, Oppstartsdato, Sluttdato) VALUES
('WF1311', 12345, NULL, NULL),
('WF1302', 12345, NULL, NULL),
('DY753', 1234567, NULL, NULL),
('SK332', 1234567, NULL, NULL),
('SK888', 12345, NULL, NULL);

INSERT INTO Delflyrute (Flyrutenummer, Nummer, PlanlagtAvgangstid, PlanlagtAnkomsttid, AvgangsFlyplass, AnkomstFlyplass) VALUES
('WF1311', 1, '15:15', '16:20', 'TRD', 'BOO'),
('WF1302', 1, '07:35', '08:40', 'BOO', 'TRD'),
('DY753', 1, '10:20', '11:15', 'TRD', 'OSL'),
('SK332', 1, '08:00', '09:05', 'OSL', 'TRD'),
('SK888', 1, '10:00', '12:10', 'TRD', 'SVG'),
('SK888', 2, '10:00', '11:10', 'TRD', 'BGO'),
('SK888', 3, '11:40', '12:10', 'BGO', 'SVG');


-- flyrutene og prisene skal inn
-- WF1311: TRD-BOO. 15:15-16:20. Ukedager: 12345 (mandag til fredag). Flys med Dash-8 100. Priser: 2018 (premium), 899 (økonomi), 599 (budsjett)
-- WF1302: BOO-TRD. 07:35-08:40. Ukedager: 12345. Flys med Dash-8 100. Priser: 2018 (premium), 899 (økonomi), 599 (budsjett)
-- DY753: TRD-OSL. 10:20-11:15. Ukedager: 1234567. Flys med Boeing 737 800. Priser: 1500, 1000, 500
-- SK332: OSL-TRD. 08:00-09:05. Ukedager: 1234567. Flys med Airbus a320neo. Priser: 1500, 1000, 500
-- SK888: TRD-BGO-SVG. Ukedager: 12345. Flys med Airbus a320neo.
--      TRD-BGO. 10:00-11:10. Priser: 2000, 1500, 800. [reise: TRD-BGO]	
--      BGO-SVG. 11:40-12:10. Priser: 1000, 700, 350. [reise: BGO-SVG]	
--      TRD-SVG. 10:00-12:10. Priser: 2200, 1700, 1000. [reise: TRD-SVG via BGO]
