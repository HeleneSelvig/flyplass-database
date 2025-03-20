SELECT f.Flyselskapskode, ft.FlytypeNavn AS Flytype, COUNT(fl.Registreringsnummer) AS AntallFly
FROM Flyselskap AS f 
JOIN Fly AS fl ON f.Flyselskapskode = fl.Flyselskapskode 
JOIN Flytype AS ft ON fl.FlytypeNavn = ft.FlytypeNavn
GROUP BY f.Navn, ft.FlytypeNavn