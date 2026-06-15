# Crossref Transformation Quality Report

- Input File: `data/magellan/magellan-crossref.jsonl`
- Overall number of Records: **4336905**

## Publication Types

               type   count
              other 1844142
proceedings-article 1370724
    journal-article 1086757
        proceedings   17703
               book   10636
       dissertation    6943

## Important Missing Fields

          field  missing_count  missing_share
            DOI        4336905       1.000000
      publisher        4336905       1.000000
            URL        4336905       1.000000
container-title        3249469       0.749260
         issued        1453068       0.335047
          title            755       0.000174
         author            171       0.000039
             id              0       0.000000
           type              0       0.000000

## Combinations most commonly missing (Top 20)

                                            missing_pattern   count
                       URL, DOI, container-title, publisher 1796471
               URL, DOI, issued, container-title, publisher 1452167
                                        URL, DOI, publisher 1087286
        title, URL, DOI, issued, container-title, publisher     593
                                URL, DOI, issued, publisher     150
title, URL, DOI, issued, author, container-title, publisher      89
       URL, DOI, issued, author, container-title, publisher      69
                title, URL, DOI, container-title, publisher      67
               URL, DOI, author, container-title, publisher       7
        title, URL, DOI, author, container-title, publisher       6
