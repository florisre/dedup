# Crossref Transformation Quality Report

- Input File: `data/dblp/dblp-crossref.jsonl`
- Overall number of Records: **4422459**

## Publication Types

               type   count
proceedings-article 2395365
    journal-article 1916901
       book-chapter   60653
        proceedings   29914
              other    9100
               book    7597
       dissertation    2929

## Important Missing Fields

          field  missing_count  missing_share
             id        4422459       1.000000
      publisher        4378240       0.990001
         author          60386       0.013654
            URL          17785       0.004022
           type              0       0.000000
            DOI              0       0.000000
          title              0       0.000000
         issued              0       0.000000
container-title              0       0.000000

## Combinations most commonly missing (Top 20)

           missing_pattern   count
             id, publisher 4346273
                id, author   31285
     id, author, publisher   26937
                   id, URL   12690
        id, URL, publisher    2931
id, URL, author, publisher    2099
                        id     179
           id, URL, author      65

## Random Example Records (n=10)

### Record 1

```json
{
  "title": [
    "AERPAW Vehicles: Hardware and Software Choices."
  ],
  "type": "proceedings-article",
  "DOI": "10.1145/3539493.3539583",
  "URL": "db/conf/mobisys/dronet2022.html#FunderburkKSSGD22",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Mark Funderburk",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "John Kesler",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Keshav Sridhar",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Mihail L. Sichitiu",
      "ORCID": "0000-0002-5186-842X",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Ismail Gven",
      "ORCID": "0000-0002-1387-6242",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Rudra Dutta",
      "ORCID": "0000-0002-7840-4182",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Thomas Zajkowski",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Vuk Marojevic",
      "ORCID": "0000-0002-1217-7052",
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "DroNet@MobiSys"
  ],
  "page": "37-42",
  "issued": {
    "date-parts": [
      [
        2022
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/mobisys/FunderburkKSSGD22",
  "mdate": "2023-09-30",
  "@publtype": null,
  "crossref": "conf/mobisys/2022dronet"
}
```

### Record 2

```json
{
  "title": [
    "Modifications of Differential Evolution with Composite Trial Vector Generation Strategies."
  ],
  "type": "proceedings-article",
  "DOI": "10.1007/978-3-642-32922-7_12",
  "URL": "db/conf/softcomp/soco2012.html#Tvrdik12",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Josef Tvrdk",
      "ORCID": null,
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "SOCO"
  ],
  "page": "113-122",
  "issued": {
    "date-parts": [
      [
        2012
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/softcomp/Tvrdik12",
  "mdate": "2017-05-23",
  "@publtype": null,
  "crossref": "conf/softcomp/2012"
}
```

### Record 3

```json
{
  "title": [
    "Parallel simulated annealing for solving the room assignment problem on shared and distributed memory platforms."
  ],
  "type": "proceedings-article",
  "DOI": "10.1145/1500879.1500900",
  "URL": "db/conf/compsystech/compsystech2008.html#Lazarova08",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Milena Lazarova",
      "ORCID": "0000-0002-8256-0831",
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "CompSysTech"
  ],
  "page": "18",
  "issued": {
    "date-parts": [
      [
        2008
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/compsystech/Lazarova08",
  "mdate": "2020-10-25",
  "@publtype": null,
  "crossref": "conf/compsystech/2008"
}
```

### Record 4

```json
{
  "title": [
    "Cyclostationarity Based Multi-Antenna Spectrum Sensing in Cognitive Radio Networks."
  ],
  "type": "proceedings-article",
  "DOI": "10.1109/VETECS.2010.5493673",
  "URL": "db/conf/vtc/vtc2010s.html#ZhongGZQ10",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Guohui Zhong",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Jiaming Guo",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Zhen Zhao",
      "ORCID": "0009-0005-7270-1177",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Daiming Qu",
      "ORCID": null,
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "VTC Spring"
  ],
  "page": "1-5",
  "issued": {
    "date-parts": [
      [
        2010
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/vtc/ZhongGZQ10",
  "mdate": "2025-07-04",
  "@publtype": null,
  "crossref": "conf/vtc/2010s"
}
```

### Record 5

```json
{
  "title": [
    "Compressive image recovery using recurrent generative model."
  ],
  "type": "proceedings-article",
  "DOI": "10.1109/ICIP.2017.8296572",
  "URL": "db/conf/icip/icip2017.html#DaveVM17",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Akshat Dave",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Anil Kumar Vadathya",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Kaushik Mitra",
      "ORCID": "0000-0001-6747-9050",
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "ICIP"
  ],
  "page": "1702-1706",
  "issued": {
    "date-parts": [
      [
        2017
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/icip/DaveVM17",
  "mdate": "2022-10-02",
  "@publtype": null,
  "crossref": "conf/icip/2017"
}
```

### Record 6

```json
{
  "title": [
    "utage capacity in CDMA systems using receive antenna diversity and fast power control."
  ],
  "type": "proceedings-article",
  "DOI": "10.1109/ICC.2003.1204104",
  "URL": "db/conf/icc/icc2003.html#TokgozR03",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Yeliz Tokgoz",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Bhaskar D. Rao",
      "ORCID": null,
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "ICC"
  ],
  "page": "3493-3497",
  "issued": {
    "date-parts": [
      [
        2003
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/icc/TokgozR03",
  "mdate": "2017-05-25",
  "@publtype": null,
  "crossref": "conf/icc/2003"
}
```

### Record 7

```json
{
  "title": [
    "A Deep Learning Model for Recognizing Pediatric Congenital Heart Diseases Using Phonocardiogram Signals."
  ],
  "type": "proceedings-article",
  "DOI": "10.22489/CinC.2023.146",
  "URL": "db/conf/cinc/cinc2023.html#HassanuzzamanHAAKM23",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Md Hassanuzzaman",
      "ORCID": "0000-0002-4751-3773",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Nurul Akhtar Hasan",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Mohammad Abdullah-Al-Mamun",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Khawza I. Ahmed",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Ahsan H. Khandoker",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Raqibul Mostafa",
      "ORCID": null,
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "CinC"
  ],
  "page": "1-4",
  "issued": {
    "date-parts": [
      [
        2023
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/cinc/HassanuzzamanHAAKM23",
  "mdate": "2024-05-07",
  "@publtype": null,
  "crossref": "conf/cinc/2023"
}
```

### Record 8

```json
{
  "title": [
    "An efficient algorithm for keyframe-based motion retrieval in the presence of temporal deformations."
  ],
  "type": "proceedings-article",
  "DOI": "10.1145/1460096.1460169",
  "URL": "db/conf/mir/mir2008.html#BaakMS08",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Andreas Baak",
      "ORCID": null,
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Meinard Mller",
      "ORCID": "0000-0001-6062-7524",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Hans-Peter Seidel",
      "ORCID": null,
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "Multimedia Information Retrieval"
  ],
  "page": "451-458",
  "issued": {
    "date-parts": [
      [
        2008
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/mir/BaakMS08",
  "mdate": "2018-11-06",
  "@publtype": null,
  "crossref": "conf/mir/2008"
}
```

### Record 9

```json
{
  "title": [
    "Geodesign Teaching Experience and Alternative Urban Parameters: Using Completeness Indicators on GISColab Platform."
  ],
  "type": "proceedings-article",
  "DOI": "10.1007/978-3-031-10545-6_14",
  "URL": "db/conf/iccsa/iccsa2022-w3.html#RosaMA22",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Ashiley Adelaide Rosa",
      "ORCID": "0000-0003-2497-5462",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Ana Clara Mouro Moura",
      "ORCID": "0000-0001-6823-1938",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "Beatriz Maria Fernandes Arajo",
      "ORCID": "0000-0002-0218-7476",
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "ICCSA (Workshops 3)"
  ],
  "page": "194-209",
  "issued": {
    "date-parts": [
      [
        2022
      ]
    ]
  },
  "volume": null,
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "conf/iccsa/RosaMA22",
  "mdate": "2022-08-08",
  "@publtype": null,
  "crossref": "conf/iccsa/2022-w3"
}
```

### Record 10

```json
{
  "title": [
    "Highly efficient numerical algorithm based on random trees for accelerating parallel Vlasov-Poisson simulations."
  ],
  "type": "journal-article",
  "DOI": "10.1016/j.jcp.2013.05.025",
  "URL": "db/journals/jcphy/jcphy250.html#AcebronR13",
  "author": [
    {
      "given": "",
      "family": "",
      "name": "Juan A. Acebrn",
      "ORCID": "0000-0003-3189-2577",
      "affiliation": []
    },
    {
      "given": "",
      "family": "",
      "name": "ngel Rodrguez-Rozas",
      "ORCID": "0000-0002-9703-1043",
      "affiliation": []
    }
  ],
  "publisher": null,
  "institution": [],
  "container-title": [
    "J. Comput. Phys."
  ],
  "page": "224-245",
  "issued": {
    "date-parts": [
      [
        2013
      ]
    ]
  },
  "volume": "250",
  "issue": null,
  "series-title": [
    null
  ],
  "ISBN": [
    null
  ],
  "key": "journals/jcphy/AcebronR13",
  "mdate": "2020-02-19",
  "@publtype": null,
  "crossref": null
}
```
