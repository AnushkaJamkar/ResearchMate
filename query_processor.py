import re


ABBREVIATIONS = {
    "bfs": "breadth-first search",
    "dfs": "depth-first search",
    "csp": "constraint satisfaction problem",
    "ucs": "uniform cost search",
    "ml": "machine learning",
    "nlp": "natural language processing",
    "ai": "artificial intelligence",
    "rl": "reinforcement learning",
    "ann": "artificial neural network"
}


def preprocess_query(query):

    query = query.strip().lower()

    for abbreviation, full_form in ABBREVIATIONS.items():

        query = re.sub(
            r"\b" + abbreviation + r"\b",
            full_form,
            query
        )

    return query


if __name__ == "__main__":

    query = input("Enter question: ")

    print("Original:", query)
    print("Processed:", preprocess_query(query))