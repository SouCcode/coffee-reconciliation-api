# Final Project - Reconciliation service for a dataset (Project Idea 2.2)
# My server provides a Reconciliation API for a Coffee Quality dataset
# The dataset was sourced from Kaggle (Coffee Quality Institute - CQI data)
# This server was built with Flask and connects to OpenRefine as the client

from flask import Flask, request, jsonify
import pandas as pd
import json

# Configurations
SERVICE_NAME = "Coffee Quality Reconciliation Service"
SERVICE_VERSION = "1.0"
ENTITY_TYPE_ID = "coffee"
ENTITY_TYPE_NAME = "Coffee"

# Create a flask app server instance
app = Flask(__name__)

# Load coffee csv into memory on server start
df = pd.read_csv('csv_data/coffee.csv')

# Set entry point for with and without trailing slash
@app.route('/reconcile', methods=['GET', 'POST'])
@app.route('/reconcile/', methods=['GET', 'POST'])

def reconcile():
    
    # Handle incoming requests, return service intro for connection
    if request.method == 'GET' or (request.method == 'POST' and not request.form.get('queries')):
        
        # jsonify to convert python into json for openrefine
        service_data = json.dumps({
            "name": SERVICE_NAME,
            "identifierSpace": "http://localhost:5000/",
            "schemaSpace": "http://localhost:5000/",
            "defaultTypes": [{"id": ENTITY_TYPE_ID, "name": ENTITY_TYPE_NAME}]
        })
        
        # Handle JSONP callback for query 200
        callback = request.args.get('callback')
        if callback:
            return f"{callback}({service_data})", 200, {'Content-Type': 'application/javascript'}
        return service_data, 200, {'Content-Type': 'application/json'}
    
    # If queries received, convert json str to python dict
    queries_str = request.form.get('queries')

    if queries_str:
        queries = json.loads(queries_str)
        results = {}
        
        for query_id, query in queries.items():

            # Lowercase to standardise
            query_text = query['query'].lower()
            
            # Search df for matching rows, return false if none to prevent crash
            matches = df[
                df['Species'].str.lower().str.contains(query_text, na=False) |
                df['Continent.of.Origin'].str.lower().str.contains(query_text, na=False) |
                df['Country.of.Origin'].str.lower().str.contains(query_text, na=False) |
                # Harvest year is converted to str first
                df['Harvest.Year'].astype(str).str.lower().str.contains(query_text, na=False) |
                df['Variety'].str.lower().str.contains(query_text, na=False) |
                df['Color'].str.lower().str.contains(query_text, na=False) |
                df['Processing.Method'].str.lower().str.contains(query_text, na=False)
            ].head(5)
            
            # Confidence score based on matches found, low match = high confidence
            score = round(100 / len(matches)) if len(matches) > 0 else 0

            # Openrefine reconcillation standard field (id, name, score, match, type)
            entities = []
            for _, row in matches.iterrows():
                entities.append({
                    "id": str(row['REC_ID']),
                    "name": f"{row['Species']} - {str(row['Variety']) if pd.notna(row['Variety']) else 'Unknown Variety'} - {row['Country.of.Origin']}",
                    "score": score,
                    "match": True,
                    "type": [{"id": ENTITY_TYPE_ID, "name": ENTITY_TYPE_NAME}]
                })
            
            # Return results based on query id
            results[query_id] = {"result": entities}

        # Return python dict back to json text
        return jsonify(results)
    

#Start server when file is directly ran
if __name__ == '__main__':
    app.run(debug=True)


