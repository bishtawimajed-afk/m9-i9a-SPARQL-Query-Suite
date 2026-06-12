# queries.py

def q1():
    """
    Q1 — List all authors who have published at venue :NeurIPS.
    """
    return """
    PREFIX : <http://aispire.example.org/publications/>
    
    SELECT DISTINCT ?author
    WHERE {
        ?paper :authoredBy ?author .
        ?paper :publishedIn :NeurIPS .
    }
    """

def q2():
    """
    Q2 — For each topic, count the number of papers on that topic.
    """
    return """
    PREFIX : <http://aispire.example.org/publications/>
    
    SELECT ?topic (COUNT(?paper) AS ?n)
    WHERE {
        ?paper :topic ?topic .
    }
    GROUP BY ?topic
    """

def q3():
    """
    Q3 — List all author–coauthor pairs in CANONICAL FORM.
    """
    return """
    PREFIX : <http://aispire.example.org/publications/>
    
    SELECT DISTINCT ?a ?b
    WHERE {
        ?paper :authoredBy ?a , ?b .
        FILTER (STR(?a) < STR(?b))
    }
    """

def q4():
    """
    Q4 — List every paper and its DOI, with the DOI OPTIONAL.
    """
    return """
    PREFIX : <http://aispire.example.org/publications/>
    
    SELECT ?paper ?doi
    WHERE {
        ?paper a :Paper .
        OPTIONAL { ?paper :doi ?doi . }
    }
    """

def q5():
    """
    Q5 — Return TRUE if any author has more than 10 papers; otherwise FALSE.
    """
    return """
    PREFIX : <http://aispire.example.org/publications/>
    
    ASK {
        ?paper :authoredBy ?author .
    }
    GROUP BY ?author
    HAVING (COUNT(?paper) > 10)
    """

def q6():
    """
    Q6 — Return a graph (CONSTRUCT) of all papers published in 2023.
    """
    return """
    PREFIX : <http://aispire.example.org/publications/>
    
    CONSTRUCT {
        ?paper :authoredBy ?author .
    }
    WHERE {
        ?paper :year 2023 .
        ?paper :authoredBy ?author .
    }
    """

def q7():
    """
    Q7 — Return the top 5 most-cited papers ordered by descending citation count.
    """
    return """
    PREFIX : <http://aispire.example.org/publications/>
    
    SELECT ?paper ?cc
    WHERE {
        ?paper :citationCount ?cc .
    }
    ORDER BY DESC(?cc)
    LIMIT 5
    """

def q8():
    """
    Q8 — List all authors whose name matches "Hinton" via skos:prefLabel OR skos:altLabel.
    """
    return """
    PREFIX : <http://aispire.example.org/publications/>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
    
    SELECT DISTINCT ?author
    WHERE {
        ?author ?label "Hinton" .
        FILTER (?label = skos:prefLabel || ?label = skos:altLabel)
    }
    """