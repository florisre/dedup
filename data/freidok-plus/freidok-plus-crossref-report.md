# Crossref Transformation Quality Report

- Input File: `data/freidok_data/freidok_full_dump-crossref.jsonl`
- Overall number of Records: **265000**

## Publication Types

           type  count
          other 133531
journal-article 123428
           book   6821
 posted-content    753
         report    467

## Important Missing Fields

          field  missing_count  missing_share
            DOI         146941       0.554494
      publisher         127795       0.482245
container-title          97531       0.368042
         author          33480       0.126340
         issued             62       0.000234
             id              0       0.000000
            URL              0       0.000000
           type              0       0.000000
          title              0       0.000000

## Combinations most commonly missing (Top 20)

                                missing_pattern  count
                                         <none> 105988
                DOI, container-title, publisher  49399
                                 DOI, publisher  37839
        DOI, author, container-title, publisher  30462
                                            DOI  22140
                     container-title, publisher   8415
                           DOI, container-title   4899
                   DOI, author, container-title   1894
                                container-title   1662
                                      publisher   1174
             author, container-title, publisher    420
                        author, container-title    320
                                    DOI, author    203
                                         author     80
                         DOI, author, publisher     43
DOI, issued, author, container-title, publisher     40
           DOI, issued, author, container-title     18
        DOI, issued, container-title, publisher      2
                         DOI, issued, publisher      1
                                    DOI, issued      1

## Random Example Records (n=10)

### Record 1

```json
{
  "id": 154087,
  "DOI": "10.1021/acschembio.9b00423",
  "URL": "https://freidok.uni-freiburg.de/data/154087",
  "title": [
    "Arabidopsis ITPK1 and ITPK2 have an evolutionarily conserved phytic acid kinase activity"
  ],
  "type": "journal-article",
  "container-title": [
    "ACS chemical biology"
  ],
  "ISSN": [
    "1554-8937"
  ],
  "issn-type": [
    {
      "value": "1554-8937",
      "type": "pissn"
    }
  ],
  "volume": "14",
  "issue": "10",
  "page": "2127-2133",
  "publisher": "American Chemical Society (ACS)",
  "publisher-location": "Washington, DC",
  "issued": {
    "date-parts": [
      [
        2019
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2020,
        1,
        17,
        13,
        17,
        0
      ]
    ],
    "timestamp": 1579267020,
    "date-time": "2020-01-17T13:17:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2020,
        1,
        17,
        13,
        17,
        0
      ]
    ],
    "timestamp": 1579267020,
    "date-time": "2020-01-17T13:17:00Z"
  },
  "author": [
    {
      "family": "Laha",
      "given": "Debabrata",
      "ORCID": "https://orcid.org/0000-0002-7823-5489",
      "authenticated-orcid": false
    },
    {
      "family": "Parvin",
      "given": "Nargis",
      "ORCID": "https://orcid.org/0000-0002-7744-1408",
      "authenticated-orcid": false
    },
    {
      "family": "Hofer",
      "given": "Alexandre",
      "ORCID": "https://orcid.org/0000-0001-6396-3689",
      "authenticated-orcid": false
    },
    {
      "family": "Giehl",
      "given": "Ricardo F. H.",
      "ORCID": "https://orcid.org/0000-0003-1006-3163",
      "authenticated-orcid": false
    },
    {
      "family": "Fernandez-Rebollo",
      "given": "Nicolas"
    },
    {
      "family": "Wirén",
      "given": "Nicolaus von",
      "ORCID": "https://orcid.org/0000-0002-4966-425X",
      "authenticated-orcid": false
    },
    {
      "family": "Saiardi",
      "given": "Adolfo",
      "ORCID": "https://orcid.org/0000-0002-4351-0081",
      "authenticated-orcid": false
    },
    {
      "family": "Jessen",
      "given": "Henning",
      "ORCID": "https://orcid.org/0000-0002-1025-9484",
      "authenticated-orcid": true,
      "affiliation": [
        {
          "name": "Pharmazeutische und Medizinische Chemie"
        },
        {
          "name": "CIBSS - Centre for Integrative Biological Signalling Studies"
        }
      ]
    },
    {
      "family": "Schaaf",
      "given": "Gabriel",
      "ORCID": "https://orcid.org/0000-0001-9022-4515",
      "authenticated-orcid": false
    }
  ],
  "abstract": "Diphospho-myo-inositol polyphosphates, also termed inositol pyrophosphates, are molecular messengers containing at least one high-energy phosphoanhydride bond and regulate a wide range of cellular processes in eukaryotes. While inositol pyrophosphates InsP7 and InsP8 are present in different plant species, both the identity of enzymes responsible for InsP7 synthesis and the isomer identity of plant InsP7 remain unknown. This study demonstrates that Arabidopsis ITPK1 and ITPK2 catalyze the phosphorylation of phytic acid (InsP6) to the symmetric InsP7 isomer 5-InsP7 and that the InsP6 kinase activity of ITPK enzymes is evolutionarily conserved from humans to plants. We also show by 31P nuclear magnetic resonance that plant InsP7 is structurally identical to the in vitro InsP6 kinase products of ITPK1 and ITPK2. Our findings lay the biochemical and genetic basis for uncovering physiological processes regulated by 5-InsP7 in plants. (eng)",
  "license": [
    {
      "URL": "https://creativecommons.org/licenses/by-nc/4.0/deed.de",
      "content-version": "unspecified",
      "delay-in-days": 0
    }
  ]
}
```

### Record 2

```json
{
  "id": 258354,
  "DOI": "10.14512/tatup.33.2.55",
  "URL": "https://freidok.uni-freiburg.de/data/258354",
  "title": [
    "ELSI-Forschende für technische Innovationen in der Pflege: Perspektiven zwischen kritischer Distanz und anwendungsbezogener Einflussnahme"
  ],
  "type": "journal-article",
  "container-title": [
    "Zeitschrift für Technikfolgenabschätzung in Theorie und Praxis"
  ],
  "ISSN": [
    "2567-8833"
  ],
  "issn-type": [
    {
      "value": "2567-8833",
      "type": "pissn"
    }
  ],
  "volume": "33",
  "issue": "2",
  "page": "55-61",
  "publisher": "oekom verlag GmbH",
  "publisher-location": "München",
  "issued": {
    "date-parts": [
      [
        2024
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2024,
        10,
        24,
        10,
        20,
        0
      ]
    ],
    "timestamp": 1729765200,
    "date-time": "2024-10-24T10:20:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2024,
        10,
        24,
        10,
        20,
        0
      ]
    ],
    "timestamp": 1729765200,
    "date-time": "2024-10-24T10:20:00Z"
  },
  "author": [
    {
      "family": "Beume",
      "given": "Daniel Peter",
      "ORCID": "https://orcid.org/0009-0000-2398-8267",
      "authenticated-orcid": false
    },
    {
      "family": "Matsuzaki",
      "given": "Hironori",
      "ORCID": "https://orcid.org/0000-0002-7615-9275",
      "authenticated-orcid": false
    },
    {
      "family": "Schön",
      "given": "Isabel",
      "ORCID": "https://orcid.org/0009-0007-7089-650X",
      "authenticated-orcid": false
    },
    {
      "family": "Ziegler",
      "given": "Sven",
      "ORCID": "https://orcid.org/0000-0003-1932-0787",
      "authenticated-orcid": true,
      "affiliation": [
        {
          "name": "Pflegepraxiszentrum Freiburg"
        },
        {
          "name": "Pflegedirektion"
        }
      ]
    },
    {
      "family": "Häfner",
      "given": "Luisa",
      "ORCID": "https://orcid.org/0009-0008-4322-4983",
      "authenticated-orcid": false,
      "affiliation": [
        {
          "name": "Pflegepraxiszentrum Freiburg"
        },
        {
          "name": "Pflegedirektion"
        }
      ]
    },
    {
      "family": "Jansen",
      "given": "Mareike Tabea"
    }
  ],
  "abstract": "Der Beitrag präsentiert Ergebnisse einer selbst-reflexiven Auseinandersetzung mit der Rolle der Forschung zu ethi-schen, rechtlichen und sozialen Implikationen (ELSI) in Projekten, die sich die Entwicklung und Implementierung von Techniklösungen für die Pflege zum Ziel machen. Anhand von vier Perspektiven der ELSI-For-schung wird ihre Bedeutung für dieses Vorhaben untersucht: (1) ELSI-Forschung als ‚Beitrag zur Akzeptanzförderung‘, (2) ELSI-Forschung als ‚Prüfsiegel für neue Technologien‘, (3) ELSI-Forschung als ‚distanziert-kritische Beobachtung‘, (4) ELSI-Forschung als ‚Bestandteil der inte-grierten Forschung‘. Es wird deutlich, dass diese Perspektiven sich danach unterscheiden, wie sie sich im Spannungsfeld zwischen den Ansprüchen eines wissenschaftlich begründeten Selbstverständnis-ses und der Erfüllung praktischer und normativer Anforderungen des Untersuchungsfeldes verorten. Aus der Einsicht in diese Unterschiede ergeben sich Anhaltspunkte für die Gestaltung einer ELSI-Forschung, die ihre vermittelnde Rolle für den Wissenstransfer zwischen Technik-entwicklung und Techniknutzung selbstkritisch reflektieren kann (ger)",
  "license": [
    {
      "URL": "https://creativecommons.org/licenses/by/4.0/deed.de",
      "content-version": "unspecified",
      "delay-in-days": 0
    }
  ]
}
```

### Record 3

```json
{
  "id": 88740,
  "DOI": "10.1055/s-0030-1261558",
  "URL": "https://freidok.uni-freiburg.de/data/88740",
  "title": [
    "L-Laktat/Kreatinin-Quotient im Urin zur Identifikation von asphyktischen Neugeborenen mit schwerer hypoxisch-ischämischerEnzephalopathie"
  ],
  "type": "journal-article",
  "container-title": [
    "Klinische Pädiatrie"
  ],
  "ISSN": [
    "0300-8630"
  ],
  "issn-type": [
    {
      "value": "0300-8630",
      "type": "pissn"
    }
  ],
  "volume": "222",
  "issue": "S 01",
  "publisher": "Georg Thieme Verlag KG",
  "issued": {
    "date-parts": [
      [
        2010
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2019,
        3,
        15,
        15,
        44,
        0
      ]
    ],
    "timestamp": 1552664640,
    "date-time": "2019-03-15T15:44:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2019,
        3,
        15,
        15,
        44,
        0
      ]
    ],
    "timestamp": 1552664640,
    "date-time": "2019-03-15T15:44:00Z"
  },
  "author": [
    {
      "family": "Hentz",
      "given": "Anne-Laure"
    },
    {
      "family": "Saß",
      "given": "Jörn-Oliver",
      "ORCID": "https://orcid.org/0000-0003-2903-4872",
      "authenticated-orcid": false
    },
    {
      "family": "Korinthenberg",
      "given": "Rudolf",
      "ORCID": "https://orcid.org/0000-0002-4638-3460",
      "authenticated-orcid": false
    },
    {
      "family": "Krüger",
      "given": "Marcus",
      "ORCID": "https://orcid.org/0000-0003-2008-4582",
      "authenticated-orcid": false
    }
  ],
  "license": [
    {
      "URL": "--",
      "content-version": "unspecified",
      "delay-in-days": 0
    }
  ]
}
```

### Record 4

```json
{
  "id": 188732,
  "URL": "https://freidok.uni-freiburg.de/data/188732",
  "title": [
    "Poster: Was macht Holz so attraktiv? Die Transformation von Kundenwünschen in technische Materialkennwerte / What makes wood so attractive? Transforming customers’ emotions into material characteristics"
  ],
  "type": "other",
  "issued": {
    "date-parts": [
      [
        2011
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2021,
        2,
        22,
        14,
        15,
        0
      ]
    ],
    "timestamp": 1614003300,
    "date-time": "2021-02-22T14:15:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2021,
        2,
        22,
        14,
        15,
        0
      ]
    ],
    "timestamp": 1614003300,
    "date-time": "2021-02-22T14:15:00Z"
  },
  "author": [
    {
      "family": "Becker",
      "given": "Gero"
    }
  ]
}
```

### Record 5

```json
{
  "id": 212248,
  "URL": "https://freidok.uni-freiburg.de/data/212248",
  "title": [
    "Die Bedeutung der Rentierwirtschaft im Raum zwischen Sámi und Nationalstaat am Beispiel Norwegens"
  ],
  "type": "other",
  "issued": {
    "date-parts": [
      [
        2012
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2021,
        5,
        17,
        14,
        44,
        0
      ]
    ],
    "timestamp": 1621262640,
    "date-time": "2021-05-17T14:44:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2021,
        5,
        17,
        14,
        44,
        0
      ]
    ],
    "timestamp": 1621262640,
    "date-time": "2021-05-17T14:44:00Z"
  }
}
```

### Record 6

```json
{
  "id": 161465,
  "URL": "https://freidok.uni-freiburg.de/data/161465",
  "title": [
    "Die Qualifikation der Aufsichtsratsmitglieder. Allgemeine Anforderungen im Lichte der Ausstrahlung branchenspezifischer Regelungen"
  ],
  "type": "other",
  "publisher": "Peter Lang",
  "publisher-location": "Berlin",
  "issued": {
    "date-parts": [
      [
        2017
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2020,
        5,
        4,
        9,
        43,
        0
      ]
    ],
    "timestamp": 1588585380,
    "date-time": "2020-05-04T09:43:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2020,
        5,
        4,
        9,
        43,
        0
      ]
    ],
    "timestamp": 1588585380,
    "date-time": "2020-05-04T09:43:00Z"
  },
  "author": [
    {
      "family": "Porsch",
      "given": "Johannes"
    }
  ],
  "license": [
    {
      "URL": "https://rightsstatements.org/page/InC/1.0/",
      "content-version": "unspecified",
      "delay-in-days": 0
    }
  ]
}
```

### Record 7

```json
{
  "id": 233037,
  "DOI": "10.1111/btp.12626",
  "URL": "https://freidok.uni-freiburg.de/data/233037",
  "title": [
    "Termite diversity in Neotropical dry forests of Colombia and the potential role of rainfall in structuring termite diversity"
  ],
  "type": "journal-article",
  "container-title": [
    "Biotropica"
  ],
  "ISSN": [
    "1744-7429"
  ],
  "issn-type": [
    {
      "value": "1744-7429",
      "type": "pissn"
    }
  ],
  "volume": "51",
  "issue": "2",
  "page": "165-177",
  "publisher": "Wiley",
  "publisher-location": "Oxford",
  "issued": {
    "date-parts": [
      [
        2019
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2023,
        1,
        24,
        9,
        52,
        0
      ]
    ],
    "timestamp": 1674553920,
    "date-time": "2023-01-24T09:52:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2023,
        1,
        24,
        9,
        52,
        0
      ]
    ],
    "timestamp": 1674553920,
    "date-time": "2023-01-24T09:52:00Z"
  },
  "author": [
    {
      "family": "Casalla Daza",
      "given": "Robin",
      "ORCID": "https://orcid.org/0000-0002-1556-7865",
      "authenticated-orcid": false,
      "affiliation": [
        {
          "name": "Abteilung 2 - Evolutionsbiologie / Ökologie der Tiere"
        }
      ]
    },
    {
      "family": "Korb",
      "given": "Judith",
      "ORCID": "https://orcid.org/0000-0001-9577-9376",
      "authenticated-orcid": true,
      "affiliation": [
        {
          "name": "Abteilung 2 - Evolutionsbiologie / Ökologie der Tiere"
        }
      ]
    }
  ],
  "abstract": "Termites are ecosystem engineers that play an important role in the biotransformation and re-distribution of nutrients in soil. The dry forests are endemic repositories, but at same time, they are most threatened by extensive livestock and crop farming, fires, and climate change. In Colombia, the best-protected dry forests are located in the north. The termite fauna of dry forests are poorly known. The aim was to identify the termite species occurring in tropical dry forests of the Colombian Caribbean coast in relation to diet and precipitation, temperature, elevation, and soil properties. A total of 32 species in 1,103 occurrences were found. Termitidae accounted for 78% of the species richness with the Anoplotermes-group, Microcerotermes, and Nasutitermes being the dominant genera. Differences in species composition and abundance were found across sites. These differences may be linked to anthropogenic disturbance and polygyny and polydomy. Strikingly, our highest elevation site (334 m) had the highest species richness much higher than the two lower elevation sites. This implies an inversion of the common elevation-diversity gradient, also found for termites which can be explained by increasing precipitation with elevation in the dry forest. An analysis of termite species richness at the global scale confirms that termite species richness correlates positively with rainfall. Hence, rainfall seems to positively affect termite diversity. In line, the studied Colombian tropical dry forests had low diversity compared to rain forests. A decline of species-rich soil-feeding termites with increasing aridity may explain why the highest termite diversity occurs in humid tropical rain forests (eng)",
  "license": [
    {
      "URL": "https://creativecommons.org/licenses/by/4.0/deed.de",
      "content-version": "unspecified",
      "delay-in-days": 0
    }
  ]
}
```

### Record 8

```json
{
  "id": 233017,
  "DOI": "10.1016/j.renene.2019.10.118",
  "URL": "https://freidok.uni-freiburg.de/data/233017",
  "title": [
    "Planning and assessment of an off-grid power supply system for small settlements"
  ],
  "type": "journal-article",
  "container-title": [
    "Renewable energy"
  ],
  "ISSN": [
    "1879-0682"
  ],
  "issn-type": [
    {
      "value": "1879-0682",
      "type": "pissn"
    }
  ],
  "volume": "149",
  "page": "1271-1281",
  "publisher": "Elsevier BV",
  "publisher-location": "Amsterdam",
  "issued": {
    "date-parts": [
      [
        2020
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2023,
        1,
        23,
        15,
        30,
        0
      ]
    ],
    "timestamp": 1674487800,
    "date-time": "2023-01-23T15:30:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2023,
        1,
        23,
        15,
        30,
        0
      ]
    ],
    "timestamp": 1674487800,
    "date-time": "2023-01-23T15:30:00Z"
  },
  "author": [
    {
      "family": "Tsiaras",
      "given": "Evangelos"
    },
    {
      "family": "Papadopoulos",
      "given": "Demetrios N.",
      "ORCID": "https://orcid.org/0000-0001-6899-5217",
      "authenticated-orcid": true
    },
    {
      "family": "Antonopoulos",
      "given": "Constantinos N."
    },
    {
      "family": "Papadakis",
      "given": "Vagelis G."
    },
    {
      "family": "Coutelieris",
      "given": "Frank A."
    }
  ],
  "license": [
    {
      "URL": "--",
      "content-version": "unspecified",
      "delay-in-days": 0
    }
  ]
}
```

### Record 9

```json
{
  "id": 39300,
  "URL": "https://freidok.uni-freiburg.de/data/39300",
  "title": [
    "Die düstere Schönheit solcher Oeden\" - Zu Stifters Landschaften"
  ],
  "type": "other",
  "container-title": [
    "Sealsfield-Studien (= Schriftenreihe der Charles-Sealsfield-Gesellschaft). Bd. XII. München"
  ],
  "page": "43 - 54",
  "publisher": "(Verlag der Charles-Sealsfield-Gesellschaft)",
  "issued": {
    "date-parts": [
      [
        2000
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2019,
        3,
        15,
        15,
        9,
        0
      ]
    ],
    "timestamp": 1552662540,
    "date-time": "2019-03-15T15:09:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2019,
        3,
        15,
        15,
        9,
        0
      ]
    ],
    "timestamp": 1552662540,
    "date-time": "2019-03-15T15:09:00Z"
  },
  "author": [
    {
      "family": "Schößler",
      "given": "Franziska"
    }
  ]
}
```

### Record 10

```json
{
  "id": 245865,
  "DOI": "10.3389/fcomp.2024.1347424",
  "URL": "https://freidok.uni-freiburg.de/data/245865",
  "title": [
    "Where to mount the IMU? Validation of joint angle kinematics and sensor selection for activities of daily living"
  ],
  "type": "journal-article",
  "container-title": [
    "Frontiers in computer science"
  ],
  "ISSN": [
    "2624-9898"
  ],
  "issn-type": [
    {
      "value": "2624-9898",
      "type": "pissn"
    }
  ],
  "volume": "6",
  "page": "1347424",
  "publisher": "Frontiers Media SA",
  "publisher-location": "Lausanne",
  "issued": {
    "date-parts": [
      [
        2024
      ]
    ]
  },
  "created": {
    "date-parts": [
      [
        2024,
        3,
        8,
        14,
        55,
        0
      ]
    ],
    "timestamp": 1709909700,
    "date-time": "2024-03-08T14:55:00Z"
  },
  "deposited": {
    "date-parts": [
      [
        2024,
        3,
        8,
        14,
        55,
        0
      ]
    ],
    "timestamp": 1709909700,
    "date-time": "2024-03-08T14:55:00Z"
  },
  "author": [
    {
      "family": "Uhlenberg",
      "given": "Lena",
      "ORCID": "https://orcid.org/0000-0003-1043-7313",
      "authenticated-orcid": true,
      "affiliation": [
        {
          "name": "Intelligent Embedded Systems Lab"
        }
      ]
    },
    {
      "family": "Amft",
      "given": "Oliver",
      "ORCID": "https://orcid.org/0000-0001-6811-3659",
      "authenticated-orcid": true,
      "affiliation": [
        {
          "name": "Intelligent Embedded Systems Lab"
        }
      ]
    }
  ],
  "abstract": "We validate the OpenSense framework for IMU-based joint angle estimation and furthermore analyze the framework's ability for sensor selection and optimal positioning during activities of daily living (ADL). Personalized musculoskeletal models were created from anthropometric data of 19 participants. Quaternion coordinates were derived from measured IMU data and served as input to the simulation framework. Six ADLs, involving upper and lower limbs were measured and a total of 26 angles analyzed. We compared the joint kinematics of IMU-based simulations with those of optical marker-based simulations for most important angles per ADL. Additionally, we analyze the influence of sensor count on estimation performance and deviations between joint angles, and derive the best sensor combinations. We report differences in functional range of motion (fRoMD) estimation performance. Results for IMU-based simulations showed MAD, RMSE, and fRoMD of 4.8°, 6.6°, 7.2° for lower limbs and for lower limbs and 9.2°, 11.4°, 13.8° for upper limbs depending on the ADL. Overall, sagittal plane movements (flexion/extension) showed lower median MAD, RMSE, and fRoMD compared to transversal and frontal plane movements (rotations, adduction/abduction). Analysis of sensor selection showed that after three sensors for the lower limbs and four sensors for the complex shoulder joint, the estimation error decreased only marginally. Global optimum (lowest RMSE) was obtained for five to eight sensors depending on the joint angle across all ADLs. The sensor combinations with the minimum count were a subset of the most frequent sensor combinations within a narrowed search space of the 5% lowest error range across all ADLs and participants. Smallest errors were on average < 2° over all joint angles. Our results showed that the open-source OpenSense framework not only serves as a valid tool for realistic representation of joint kinematics and fRoM, but also yields valid results for IMU sensor selection for a comprehensive set of ADLs involving upper and lower limbs. The results can help researchers to determine appropriate sensor positions and sensor configurations without the need for detailed biomechanical knowledge. (eng)",
  "license": [
    {
      "URL": "https://creativecommons.org/licenses/by/4.0/deed.de",
      "content-version": "unspecified",
      "delay-in-days": 0
    }
  ]
}
```
