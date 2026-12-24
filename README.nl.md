# Control Charts and Machine Learning for Anomaly Detection in Manufacturing

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

Redacteur · Kim Phuc Tran  
Springer · 2022 · Springer Series in Reliability Engineering

[Boek bij Springer](https://link.springer.com/book/10.1007/978-3-030-83819-5) · [Experiment starten](https://kimphuctran.github.io/control-charts-machine-learning/?lang=nl) · [Pythonmodel](lab.py) · [Oefeningen](EXERCISES.md) · [BibTeX](book.bib)

## Welke regelkaart ontdekt een kleine verschuiving eerder?

Een procesmeting verschuift omhoog. Volg een eenzijdige Shewhartkaart en een cumulatieve somkaart op gepaarde gesimuleerde meetreeksen. Elke proef stopt uiterlijk bij de 2.000e waarneming.

[![Voorbeeld van het experiment met de standaardinstellingen](preview.webp)](https://kimphuctran.github.io/control-charts-machine-learning/?lang=nl)

Bij een verschuiving van 0,75 standaardafwijking is het geschatte gemiddelde aantal waarnemingen tot het alarm 48,66 voor Shewhart en 13,47 voor CUSUM. Per proef tellen maximaal 2.000 waarnemingen mee.

Gebruik de situatie zonder verschuiving als referentie. Vergelijk de gemiddelden bij een beheerst proces met hun Monte Carlo-standaardfouten voordat je een verandering in de detectietijd interpreteert.

## Het voorbeeld reproduceren

[Download het practicum](https://github.com/kimphuctran/control-charts-machine-learning/archive/refs/heads/master.zip), pak het archief uit en open een terminal in de map met `lab.py`. Gebruik Python 3.10 of hoger. Het model gebruikt alleen de standaardbibliotheek.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Open `index.html` om offline te werken. Kies **Vergelijking vastzetten**, verplaats een schuifregelaar en vergelijk de nieuwe balken met de zwarte streepjes. Onder **Deze instellingen in Python reproduceren** vind je de opdracht voor de gekozen waarden. Het CSV-bestand bevat de onafgeronde resultaten.

Voer in de hoofdmap van de repository `python tools/build.py` uit om alle instellingen opnieuw door te rekenen en `index.html` opnieuw op te bouwen. Het script leest de [boekgegevens](book.json) en voert voor elke instelling `lab.py` uit.

## Boekgegevens

ISBN gedrukt boek 978-3-030-83818-8 · ISBN e-boek 978-3-030-83819-5 · [DOI 10.1007/978-3-030-83819-5](https://doi.org/10.1007/978-3-030-83819-5)

De naamsvermelding heeft betrekking op het boek. Dit zelfstandige lesvoorbeeld gebruikt gesimuleerde gegevens. Het bevat geen tekst of onderzoeksresultaten uit de hoofdstukken.

[Alle practica](https://kimphuctran.github.io/book-labs/?lang=nl) · [Boeken en conferentiebundels](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
