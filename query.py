import argparse
import sys
import requests
from rdflib import Graph
import queries

FUSEKI_URL = "http://localhost:3030/dataset/sparql"
LOCAL_TTL = "data/publications.ttl"

def format_value(val_str):
    if not val_str:
        return ""
    if "http://aispire.example.org/publications/" in val_str:
        return ":" + val_str.split("/")[-1]
    return val_str

def run_via_fuseki(query):
    query_upper = query.strip().upper()
    headers = {'Accept': 'application/sparql-results+json'}
    if "CONSTRUCT" in query_upper:
        headers = {'Accept': 'text/turtle'}
        
    response = requests.post(FUSEKI_URL, data={'query': query}, headers=headers)
    response.raise_for_status()
    
    if "SELECT" in query_upper:
        results = response.json()
        vars_list = results["head"]["vars"]
        for row in results["results"]["bindings"]:
            output_line = []
            for var in vars_list:
                if var in row:
                    val = format_value(row[var]["value"])
                    output_line.append(f"{val:<28}")
            print(" ".join(output_line).strip())
    elif "ASK" in query_upper:
        print(response.json().get("boolean", False))
    elif "CONSTRUCT" in query_upper:
        print(response.text.strip())

def run_via_local(query):
    g = Graph()
    g.parse(LOCAL_TTL, format="turtle")
    query_upper = query.strip().upper()
    
    if "SELECT" in query_upper:
        results = g.query(query)
        for row in results:
            output_line = []
            for val in row:
                if val is not None:
                    val_str = format_value(str(val))
                    output_line.append(f"{val_str:<28}")
            print(" ".join(output_line).strip())
    elif "ASK" in query_upper:
        print(bool(g.query(query)))
    elif "CONSTRUCT" in query_upper:
        res = g.query(query)
        print(res.serialize(format="turtle").strip())

def main():
    parser = argparse.ArgumentParser(
        description="SPARQL CLI Dispatcher — Honors Track Stretch"
    )
    parser.add_argument(
        "intent", 
        type=str, 
        help="The natural language intent to dispatch to a SPARQL query."
    )
    
    args = parser.parse_args()
    user_intent = args.intent.strip()

    INTENT_MAP = {
        "list authors at NeurIPS": queries.q1(),
        "papers per topic": queries.q2(),
        "top 5 cited": queries.q7(),
        "has prolific author": queries.q5(),
        "construct 2023 papers": queries.q6()
    }

    if user_intent not in INTENT_MAP:
        print(f"Error: Unknown intent '{user_intent}'", file=sys.stderr)
        print("\nSupported intents are:", file=sys.stderr)
        for intent in INTENT_MAP.keys():
            print(f"  - \"{intent}\"", file=sys.stderr)
        sys.exit(1)

    try:
        run_via_fuseki(INTENT_MAP[user_intent])
    except (requests.exceptions.ConnectionError, Exception):
        run_via_local(INTENT_MAP[user_intent])

if __name__ == "__main__":
    main()