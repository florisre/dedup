# dedup
This repository contains the data and code required to reproduce my Master Thesis. While the thesis will not be published, data and code are provided without further context under a CC0 license.

All data has been transformed to JSONL documents, with each line being a well-formed Crossref JSON works element (see [documentation](https://api.crossref.org/swagger-ui/index.html?url=https://api.crossref.org/schema/3.0.0/works.json)). The directory's `./convert` contains the python scripts needed for each transformation.

The directory `./data` contains subdirectories with the datasets used, including bibliographic information, listing the original download date. Furthermore, a short report performed on the dataset in JSONL format (not included) lists main features & composition for each dataset.

The directory `./pipeline` contains the code used in my thesis. `01-manual-thresholds` refers to the larger comparison that was performed as a first step. `02-ml-thresholds` contains the code for the logistic regression machine learning approach. Both these files are provided as `*.ipynb` files, which can for example be executed in a jupyter lab. The code is all in python though, so local execution is also possible. `03-review` contains code for manually assessing whether predicted duplicates actually are duplicates in a CLI. Also, another script is provided to delegate this task to a LLM with OpenAI-compatible API.

Directory structure in this repository:
```tree
.
├── convert
│   ├── dblp
│   │   ├── transform.py
│   │   └── xml-jsonl.py
│   ├── freidok-plus
│   │   └── freidok-to-crossref.py
│   ├── magellan
│   │   └── csv2crossref-json.py
│   └── quality-control-crossref.py
├── data
│   ├── dblp
│   │   ├── dblp.bib
│   │   ├── dblp-crossref-report.md
│   │   └── dblp.xml.gz
│   ├── freidok-plus
│   │   ├── freidok-plus.bib
│   │   ├── freidok-plus-crossref-report.md
│   │   └── freidok-plus.jsonl
│   └── magellan-dataset
│       ├── index.md
│       ├── magellan.bib
│       └── magellan-crossref-report.md
├── LICENSE
├── pipeline
│   ├── 01-manual-thresholds
│   │   └── pipeline.ipynb
│   ├── 02-ml-thresholds
│   │   └── ml-notebook.ipynb
│   └── 03-review
│       ├── eval-human.py
│       └── eval-llm.py
└── README.md

13 directories, 20 files
```