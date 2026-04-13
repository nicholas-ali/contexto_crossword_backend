from gensim.models import KeyedVectors

# load model
model = KeyedVectors.load_word2vec_format("GoogleNews-vectors-negative300-SLIM.bin", binary=True)
# crossword words
words = {"down": "1A", "demeanor": "1D", "wolf": "2D", "atom": "3A", "apple": "3D", "fable": "4A",
         "base": "5A", "bubble": "5D", "one": "6A", "lemonade": "7A"}

def process_guess(guess):
    guess = guess.lower()
    if guess not in model:
        return {
            "status": "error",
            "message": "INVALID GUESS",
         }

    scores = []
    flag = False

    for word in words.keys():
        if guess == word:
            flag = True
            scores.append(1)
        else:
            scores.append(model.rank(word, guess)+1)
    return {
        "status": "correct" if flag else "incorrect",
        "message": f"{guess.upper()} was correct" if flag else guess.upper(),
        "scores": scores,
        "clue_id": words.get(guess)
    }

