class SimilarityAnalyzer:
    def __init__(self, blast_results):
        self.blast_results = blast_results

    def calculate_similarity(self):
        similarity_rates = {}
        for result in self.blast_results:
            probe_id = result['query_id']
            similarity = result['percent_identity']
            similarity_rates[probe_id] = similarity
        return similarity_rates