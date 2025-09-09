class CandidateDataStore:
    """
    Simulated data store for candidate info and responses.
    """

    def __init__(self):
        self.data = {}

    def save_candidate(self, candidate_id: str, info: dict):
        self.data[candidate_id] = info

    def get_candidate(self, candidate_id: str):
        return self.data.get(candidate_id, None)

    def clear_candidate(self, candidate_id: str):
        if candidate_id in self.data:
            del self.data[candidate_id]
