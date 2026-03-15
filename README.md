# Coffee Quality Reconciliation API

## Introduction
Reconciliation Service API built on a coffee quality dataset. 
This server can be called by OpenRefine as the client.

Usage overview: connect your own coffee-related dataset to OpenRefine. 
OpenRefine will send search queries to this server and the closest matches from the CQI database will be returned. Searchable data types are listed under Dataset Origins below.

## Dataset origins
The coffee dataset is sourced from Kaggle. The title is "Coffee Quality with Locations of Origin" and the data itself was sourced from Coffee Quality Institute (CQI), an internationally recognised organisation that manages the "Q" certification system.
License: CC BY-SA 4.0
Rows: 1338
Columns: 22 total.  Key columns used for reconcillation are: Species, Continent of Origin, Country of origin, Harvest year, Variety, Color and Processing Method

## Installation process
1. Ensure python is installed
2. In terminal, run "pip install -r requirements.txt" else if windows, use "py -m pip install -r requirements.txt"

## Run and connect to OpenRefine process:
1. In terminal, run "py app.py". The server should be hosted at: http://localhost:5000
2. In OpenRefine, import your own coffee dataset
3. In OpenRefine, click column dropdown > Reconcile > Start reconciling > Add standard service > Type "http://127.0.0.1:5000/reconcile" > Add service > Next > Start reconciling...
4. Data should now be reconciled against my dataset

## API Endpoints
- GET /reconcile - Returns service introduction and metadata
- POST /reconcile - Accepts search queries and returns matches

