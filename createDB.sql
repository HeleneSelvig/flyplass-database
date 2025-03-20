-- Fulgt denne siden for datatyper:
-- https://www.sqlite.org/datatype3.html
-- Vi regner dato og tid som tekst, da vi følger ISO8601-formatet

DROP TABLE IF EXISTS Setereservasjon;
DROP TABLE IF EXISTS Setekonfigurasjon;
DROP TABLE IF EXISTS Medlemskap;
DROP TABLE IF EXISTS Fordelsprogram;
DROP TABLE IF EXISTS Innsjekk;
DROP TABLE IF EXISTS Bagasjeinnsjekk;
DROP TABLE IF EXISTS Budsjett;
DROP TABLE IF EXISTS Økonomi;
DROP TABLE IF EXISTS Premium;
DROP TABLE IF EXISTS Billett;
DROP TABLE IF EXISTS Billettkjøp;
DROP TABLE IF EXISTS Kunde;
DROP TABLE IF EXISTS Delflyvning;
DROP TABLE IF EXISTS FlyvningsStatus;
DROP TABLE IF EXISTS Flyvning;
DROP TABLE IF EXISTS Delflyrute;
DROP TABLE IF EXISTS OpereresAv;
DROP TABLE IF EXISTS Flyrute;
DROP TABLE IF EXISTS Fly;
DROP TABLE IF EXISTS Flåte;
DROP TABLE IF EXISTS Flytype;
DROP TABLE IF EXISTS Flyprodusent;
DROP TABLE IF EXISTS Flyselskap;
DROP TABLE IF EXISTS Flyplass;

CREATE TABLE 'Flyplass' (
	'Flyplasskode'	TEXT NOT NULL,
	'Flyplassnavn'	TEXT NOT NULL,
	PRIMARY KEY('Flyplasskode')
);

CREATE TABLE 'Flyselskap' (
	'Flyselskapskode'	TEXT NOT NULL,
	'Navn'	TEXT NOT NULL,
	PRIMARY KEY('Flyselskapskode')
);

CREATE TABLE 'Flyprodusent' (
	'Produsentnavn'	TEXT NOT NULL,
	'Nasjonalitet'	TEXT NOT NULL,
	'Stiftelsesår'	INTEGER NOT NULL,
	PRIMARY KEY('Produsentnavn')
);

CREATE TABLE 'Flytype' (
	'FlytypeNavn'	TEXT NOT NULL,
	'Produsentnavn'	TEXT NOT NULL,
	'ProduksjonsStart'	INTEGER,
	'ProduksjonsSlutt'	INTEGER,
	'AntallSeter'	INTEGER NOT NULL,
	PRIMARY KEY('FlytypeNavn')
);

CREATE TABLE 'Flåte' (
	'Flyselskapskode' TEXT NOT NULL,
	'FlytypeNavn' TEXT NOT NULL,
	PRIMARY KEY('Flyselskapskode','FlytypeNavn'),
	FOREIGN KEY ('Flyselskapskode') REFERENCES 'Flyselskap'('Flyselskapskode'),
	FOREIGN KEY('FlytypeNavn') REFERENCES 'Flytype'('FlytypeNavn')
);

CREATE TABLE 'Fly' (
	'Registreringsnummer'	TEXT NOT NULL,
	'Serienummer'	TEXT NOT NULL,
	'Navn'	TEXT,
	'Driftsår'	INTEGER NOT NULL,
	'FlytypeNavn'	TEXT NOT NULL,
	'Flyselskapskode'	TEXT NOT NULL,
	'Flyprodusent'	TEXT NOT NULL,
	PRIMARY KEY('Registreringsnummer'),
	FOREIGN KEY('Flyprodusent') REFERENCES 'Flyprodusent'('Produsentnavn'),
	FOREIGN KEY('Flyselskapskode') REFERENCES 'Flyselskap'('Flyselskapskode'),
	FOREIGN KEY('FlytypeNavn') REFERENCES 'Flytype'('FlytypeNavn')
);

CREATE TABLE "Flyrute" (
	"Flyrutenummer"	TEXT NOT NULL,
	"Ukedagskode"	INTEGER NOT NULL,
	"Oppstartsdato"	TEXT,
	"Sluttdato"	TEXT,
	"Flyselskapskode" TEXT NOT NULL,
	"FlytypeNavn" TEXT NOT NULL,
	PRIMARY KEY("Flyrutenummer"),
	FOREIGN KEY("Flyselskapskode") REFERENCES "Flyselskap"("Flyselskapskode"),
	FOREIGN KEY("FlytypeNavn") REFERENCES "Flytype"("FlytypeNavn")
);

CREATE TABLE 'OpereresAv' (
	'Flyselskapskode' TEXT NOT NULL,
	'FlytypeNavn' TEXT NOT NULL,
	'Flyrutenummer' TEXT NOT NULL,
	PRIMARY KEY('Flyselskapskode','FlytypeNavn','Flyrutenummer'),
	FOREIGN KEY ('Flyselskapskode') REFERENCES 'Flyselskap'('Flyselskapskode'),
	FOREIGN KEY('FlytypeNavn') REFERENCES 'Flytype'('FlytypeNavn'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer')
);

CREATE TABLE 'Delflyrute' (
	'Flyrutenummer'	TEXT NOT NULL,
	'Nummer'	INTEGER NOT NULL,
	'PlanlagtAvgangstid'	TEXT NOT NULL,
	'PlanlagtAnkomsttid'	TEXT NOT NULL,
	'AvgangsFlyplass'	TEXT NOT NULL,
	'AnkomstFlyplass'	TEXT NOT NULL,
	PRIMARY KEY('Flyrutenummer','Nummer'),
	FOREIGN KEY('AnkomstFlyplass') REFERENCES 'Flyplass'('Flyplasskode'),
	FOREIGN KEY('AvgangsFlyplass') REFERENCES 'Flyplass'('Flyplasskode'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer')
);

CREATE TABLE "Flyvning" (
	'Løpenummer'	TEXT NOT NULL,
	'Flyrutenummer'	TEXT NOT NULL,
	'Dato'	TEXT NOT NULL,
	'Registreringsnummer'	TEXT,
	'Status'	TEXT NOT NULL,
	PRIMARY KEY('Løpenummer','Flyrutenummer'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer'),
	FOREIGN KEY('Registreringsnummer') REFERENCES 'Fly'('Registreringsnummer'),
	FOREIGN KEY('Status') REFERENCES 'FlyvningsStatus'('Status')
);

CREATE TABLE "FlyvningsStatus" (
	"Status" TEXT NOT NULL,
	"Løpenummer"	TEXT NOT NULL,
	"Flyrutenummer"	TEXT NOT NULL,
	PRIMARY KEY("Status", "Løpenummer", "Flyrutenummer"),
	FOREIGN KEY("Løpenummer") REFERENCES "Flyvning"("Løpenummer"),
	FOREIGN KEY("Flyrutenummer") REFERENCES "Flyrute"("Flyrutenummer")
);

CREATE TABLE 'Delflyvning' ( 
	'Flyrutenummer'	TEXT NOT NULL,
	'Løpenummer' TEXT NOT NULL,
	'Nummer'	INTEGER NOT NULL,
	'FaktiskAnkomsttid' TEXT,
	'FaktiskAvgangstid' TEXT,
	'TilFlyplass'	TEXT NOT NULL,
	'FraFlyplass'	TEXT NOT NULL,
	PRIMARY KEY('Flyrutenummer','Nummer','Løpenummer'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer'),
	FOREIGN KEY('Løpenummer') REFERENCES 'Flyvning'('Løpenummer'),
	FOREIGN KEY('FraFlyplass') REFERENCES 'Flyplass'('Flyplasskode'),
	FOREIGN KEY('TilFlyplass') REFERENCES 'Flyplass'('Flyplasskode')
);

CREATE TABLE 'Kunde' (
	'KundeID'	INTEGER NOT NULL,
	'Navn'	TEXT NOT NULL,
	'TelefonNr'	TEXT NOT NULL,
	'Epost'	TEXT NOT NULL,
	'Nasjonalitet'	TEXT NOT NULL,
	PRIMARY KEY('KundeID')
);

CREATE TABLE 'Billettkjøp' (
	'Referansenummer'	INTEGER NOT NULL,
	'Totalsum'	INTEGER NOT NULL,
	'KundeID'	INTEGER NOT NULL,
	PRIMARY KEY('Referansenummer'),
	FOREIGN KEY('KundeID') REFERENCES 'Kunde'('KundeID')
);

CREATE TABLE 'Billett' (
	'Billettnummer'	INTEGER NOT NULL,
	'Referansenummer' INTEGER NOT NULL,
	'Type' INTEGER NOT NULL,
	'Rad' INTEGER NOT NULL,
	'Bokstav' TEXT NOT NULL,
	'Nummer' INTEGER NOT NULL,
	'Løpenummer' INTEGER NOT NULL,
	'Flyrutenummer' TEXT NOT NULL,
	PRIMARY KEY('Billettnummer','Referansenummer'),
	FOREIGN KEY('Referansenummer') REFERENCES 'Billettkjøp'('Referansenummer'),
	FOREIGN KEY('Rad') REFERENCES 'Setereservasjon'('Rad')
	FOREIGN KEY('Bokstav') REFERENCES 'Setereservasjon'('Bokstav'),
	FOREIGN KEY('Nummer') REFERENCES 'Delflyvning'('Nummer'),
	FOREIGN KEY('Løpenummer') REFERENCES 'Flyvning'('Løpenummer'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer')
);

CREATE TABLE 'Budsjett' (
	'Type'	TEXT NOT NULL,
	'Nummer'	INTEGER NOT NULL,
	'Flyrutenummer'	TEXT NOT NULL,
	'Pris'	INTEGER NOT NULL,
	PRIMARY KEY('Type','Nummer','Flyrutenummer'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer'),
	FOREIGN KEY('Nummer') REFERENCES 'Delflyrute'('Nummer')
);

CREATE TABLE 'Økonomi' (
	'Type'	TEXT NOT NULL,
	'Nummer'	INTEGER NOT NULL,
	'Flyrutenummer'	TEXT NOT NULL,
	'Pris'	INTEGER NOT NULL,
	PRIMARY KEY('Type','Nummer','Flyrutenummer'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer'),
	FOREIGN KEY('Nummer') REFERENCES 'Delflyrute'('Nummer')
);

CREATE TABLE 'Premium' (
	'Type'	TEXT NOT NULL,
	'Nummer'	INTEGER NOT NULL,
	'Flyrutenummer'	TEXT NOT NULL,
	'Pris'	INTEGER NOT NULL,
	PRIMARY KEY('Type','Nummer','Flyrutenummer'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer'),
	FOREIGN KEY('Nummer') REFERENCES 'Delflyrute'('Nummer')
);

CREATE TABLE 'Bagasjeinnsjekk' (
	'Registreringsnummer'	TEXT NOT NULL,
	'Nummer'	INTEGER NOT NULL,
	'Løpenummer'	TEXT NOT NULL,
	'Flyrutenummer'	TEXT NOT NULL,
	'KundeID'	INTEGER NOT NULL,
	'Innleveringstid'	TEXT NOT NULL,
	'Vekt'	REAL NOT NULL,
	PRIMARY KEY('Registreringsnummer'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer'),
	FOREIGN KEY('KundeID') REFERENCES 'Kunde'('KundeID'),
	FOREIGN KEY('Løpenummer') REFERENCES 'Flyvning'('Løpenummer'),
	FOREIGN KEY('Nummer') REFERENCES 'Delflyvning'('Nummer')
);

CREATE TABLE 'Innsjekk' (
	'KundeID'	INTEGER NOT NULL,
	'Flyrutenummer'	TEXT NOT NULL,
	'Løpenummer'	TEXT NOT NULL,
	'Tidspunkt'	TEXT NOT NULL,
	PRIMARY KEY('KundeID','Flyrutenummer','Løpenummer'),
	FOREIGN KEY('Flyrutenummer') REFERENCES 'Flyrute'('Flyrutenummer'),
	FOREIGN KEY('KundeID') REFERENCES 'Kunde'('KundeID'),
	FOREIGN KEY('Løpenummer') REFERENCES 'Flyvning'('Løpenummer')
);

CREATE TABLE 'Fordelsprogram' (
	'Referansenummer'	INTEGER NOT NULL,
	'Flyselskapskode' INTEGER NOT NULL,
	PRIMARY KEY('Referansenummer'),
	FOREIGN KEY('Flyselskapskode') REFERENCES 'Flyselskap'('Flyselskapskode')
);

CREATE TABLE 'Medlemskap' (
	'Referansenummer'	INTEGER NOT NULL,
	'KundeID'	INTEGER NOT NULL,
	PRIMARY KEY('Referansenummer','KundeID'),
	FOREIGN KEY('KundeID') REFERENCES 'Kunde'('KundeID'),
	FOREIGN KEY('Referansenummer') REFERENCES 'Fordelsprogram'('Referansenummer')
);

CREATE TABLE 'Setekonfigurasjon' (
	'Radnummer'	INTEGER NOT NULL,
	'FlytypeNavn'	TEXT NOT NULL,
	'Seter'	INTEGER NOT NULL,
	'Nødutgang'	TEXT NOT NULL,
	'Bokstav' TEXT NOT NULL,
	PRIMARY KEY('Radnummer','FlytypeNavn'),
	FOREIGN KEY('FlytypeNavn') REFERENCES 'Flytype'('FlytypeNavn')
);

CREATE TABLE 'Setereservasjon' (
	'Rad'	INTEGER NOT NULL,
	'Bokstav'	TEXT NOT NULL,
	'Status'	TEXT NOT NULL,
	'Billettnummer' TEXT NOT NULL,
	'Referansenummer' TEXT NOT NULL,
	PRIMARY KEY('Rad','Bokstav','Billettnummer','Referansenummer'),
	FOREIGN KEY('Billettnummer') REFERENCES 'Billett'('Billettnummer'),
	FOREIGN KEY('Referansenummer') REFERENCES 'Billettkjøp'('Referansenummer')
);
