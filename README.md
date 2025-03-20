# TDT4145 Datamodellering og Databasesystemer - DB2

Gruppe nummer 145

Gruppemedlemmer: Helene Kolderup Selvig, Emma Felicia Weiby og Mari Gjul


### Innholdsfortegnelse

- [Hvordan kjøre databasen](#hvordan-kjøre-databasen)
- [Resultat fra spørringene](#resultat-fra-spørringene)
  - [Brukstilfelle 5](#brukstilfelle-5)
  - [Brukstilfelle 6](#brukstilfelle-6)
  - [Brukstilfelle 8](#brukstilfelle-8)
- [Endringer fra DB1](#endringer-fra-db1)
- [Antagelser](#antagelser)

## Hvordan kjøre databasen
Databasen initialiseres ved å kjøre [initializeDB.py](initializeDB.py). Brukstilfellene bør kjøres i kronologisk rekkefølge for å gi ønsket resultat.  

### Krav:
- Python 3 må være installert.
- SQLite er innebygd i Python. For å se tabellen i [flydb.sqlite](flydb.sqlite) kan man enkelt laste ned extentionen [SQLite Viewer](https://marketplace.visualstudio.com/items?itemName=qwtel.sqlite-viewer) i VSCode. Her kan det være fint å merke seg at man kan benytte "Refresh"-knappen i venstre hjørne om tabellen eller innhold først ikke kommer opp. Dersom du ikke ønsker å installere SQLite Viewer bør du velge alternativ 2.

### Alternativ 1:

Brukstilfellene 1-4 og 7 kan kjøres gjennom filen [runCases.py](runCases.py). Brukstilfellene kjøres kronologisk automatisk ved å kjøre de gitte filene.  

For å kjøre brukstilfelle 1-4 og 7, skriv det følgenede i terminalen:

```
$ python3 initializeDB.py
$ python3 runCases.py
```
Det er mulig å tømme alt innholdet i databasen, men fortsatt beholde de gitte tabellene. Dette gjøres ved å kjøre [initializeDB.py](initializeDB.py) på nytt.

### Alternativ 2:
 
 Et annet alternativ er at man kjører et og et brukstilfelle, og output kommer da direkte i terminalen. Dette gjelder også kun for brukstilfelle 1-4 og 7. Under vises hvordan resultatet blir om man kjører brukstilfelle 1. 
 ```
$ python3 initializeDB.py
$ python3 brukstilfelle1/brukstilfelle1.py
```
Output:
 ```
Table: Flyplass
('BOO', 'Bodø Lufthavn')
('BGO', 'Bergen lufthavn, Flesland')
('OSL', 'Oslo lufthavn, Gardermoen')
('SVG', 'Stavanger lufthavn, Sola')
('TRD', 'Trondheim lufthavn, Værnes')
```
(Merk at du må kjøre "$ python3 initializeDB.py" om du vil kjøre brukstilfelle1 igjen).

## Resultat fra spørringene

Her er resultater fra hvert brukstilfelle som inneholder en spørring, altså brukstilfeller 5, 6 og 8. Spørringene i brukstilfeller 6 og 8 krever input fra brukeren, og eksempel på input spesifiseres under hvert brukstilfelle sitt punkt under. 
 


### Brukstilfelle 5

For å kjøre brukstilfellet, skriv i terminal:

````
$ python3 brukstilfelle5/brukstilfelle5.py
````

Krever ingen input.

```
DY|Boeing 737 800|4
SK|Airbus a320neo|4
WF|Dash-8 100|3
```

### Brukstilfelle 6

For å kjøre brukstilfellet, skriv i terminal:

````
$ python3 brukstilfelle6/brukstilfelle6.py
````

Bruker blir spurt om å gi inn henholdsvis flyplass, ukedag og retning hen vil finne flyruter for. 

Flyplass skal gis som flyplasskode, og akseptert input er [BOO, BGO, OSL, SVG, TRD]. 
Ukedag gis som et tall fra 1 til 7, der 1 = mandag og 7 = søndag. Akseptert input er [1, 2, 3, 4, 5, 6, 7].
Retning er enten avgang eller ankomst, altså er akseptert input [avgang, ankomst].

Input vi har brukt for å generere output:
- Flyplass: **TRD**
- Ukedag: **4**
- Retning: **avgang**

```
Flyruter funnet:
(SK888, Avgangstid: 10:00, SVG, BGO)
(DY753, Avgangstid: 10:20, OSL)
(WF1311, Avgangstid: 15:15, BOO)
```


### Brukstilfelle 8

For å kjøre brukstilfellet, skriv i terminal:

````
$ python3 brukstilfelle8/brukstilfelle8.py
````

Bruker bes om å oppgi et flyrutenummer og en dato.

Flyrutenummer må være et gyldig flyrutenummer, som i denne miniverdenen kan velges blant [WF1311, WF1302, DY753, SK332, SK888].
Dato må oppgis på formatet YYYY-MM-DD. 

Input vi har brukt for å generere output:
- Flyrutenummer: **WF1302**
- Dato: **2025-04-01**

```
Setekonfigurasjon for flytype Dash-8 100:
Rad 1: C, D
Rad 2: A, B, C, D
Rad 3: A, B, C, D
Rad 4: A, B, C, D
Rad 5: A, B, C, D
Rad 6: A, B, C, D
Rad 7: A, B, C, D
Rad 8: A, B, C, D
Rad 9: A, B, C, D
Rad 10: A, B, C, D

Delflyvning nummer 1:
Rad 1: Ledige seter: D
Rad 2: Ledige seter: B, C, D
Rad 3: Ledige seter: B, C, D
Rad 4: Ledige seter: B, C, D
Rad 5: Ledige seter: B, C, D
Rad 6: Ledige seter: B, C, D
Rad 7: Ledige seter: B, C, D
Rad 8: Ledige seter: B, C, D
Rad 9: Ledige seter: B, C, D
Rad 10: Ledige seter: B, C, D
```
**NB!** Output er generert etter å ha kjørt brukstilfelle 7, derfor er noen seter opptatt i vår output.



## Endringer fra DB1
- Vi har fjernet flere NOT NULL-restriksjoner for å tillate større fleksibilitet ved opprettelse av data. Dette gjør det mulig å håndtere tilfeller der verdier ikke alltid er kjent på forhånd eller ikke er nødvendige under opprettelsen av en gyldig entitet. Fjernede NOT NULL-restriksjoner:
  - ProduksjonsStart og ProduksjonsSlutt i Flytype
  - Navn i Fly
  - Oppstartsdato og Sluttdato i Flyrute
  - Registreringsnummer i Flyvning
- Endret Nødutgang i Setekonfigurasjon fra integer til text for å registrere verdien som "TRUE" eller "FALSE".
- Lagt til attributtet Bokstaver i Setekonfigurasjon for å kunne registrere setenavn per rad.
- Flyttet relasjonen HarPris fra Pris-Delflyvning til Pris-Delflyrute, da pris er knyttet til flyruten.
- Fjernet attributtet TidOpprettet fra Pris og TidKjøpt fra Billett, siden vi ikke lagrer tidligere priser.
- Gjorde Pris til en svak klasse til Delflyrute.
- Endret kardinalitet fra (0,n) til (1,1) mellom Flyrute og OpereresAv. 
- Endret FlyvninsStatus til en svak klasse med kun ett attributt, Status.


## Antagelser
- Med "skal være tom" tolker vi som at det ikke skal være noen kolonner, tabeller, eller noe som helst i flydb.sqlite filen.
- Vi antar at i Brukstilfelle 7 når det står "Bestillinger" refererer dette til Billettkjøp.
- Vi antar at Rad og Bokstav i Setereservasjon er en del av Radnummmrer og Bokstav i Setekonfigurasjon til den gjellende Flytypen som hører til Flyruten man oppretter en Billett for.
- Antar at Nødutgang i Setekonfigurasjon enten er "TRUE" eller "FALSE".
