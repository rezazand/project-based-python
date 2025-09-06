class Scorer:
    def __init__(self,score=9):
        self._score = score
    
    def reduce_score(self):
        self._score=max(self._score - 10,0)


    @property
    def score(self):
        return self._score
    
    @score.setter
    def score(self,score):
        self._score = score
        