"""NLP categorization: TF-IDF features + Logistic Regression.

It starts from the seed phrases below and also learns from every
transaction already stored, so user corrections improve later guesses.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

SEED = {
    "Food": "swiggy zomato restaurant cafe coffee pizza dominos mcdonalds kfc lunch dinner breakfast biryani bakery starbucks",
    "Groceries": "bigbasket blinkit zepto dmart grocery supermarket vegetables fruits milk kirana provisions instamart",
    "Transport": "uber ola rapido metro bus train irctc petrol diesel fuel parking toll cab auto flight indigo",
    "Shopping": "amazon flipkart myntra ajio clothes shoes electronics mall store purchase decathlon croma nykaa",
    "Bills": "electricity water gas broadband wifi recharge airtel jio postpaid insurance premium utility bill",
    "Rent": "rent landlord house flat maintenance pg hostel",
    "Entertainment": "movie bookmyshow pvr inox game steam concert event bowling party",
    "Subscriptions": "netflix spotify prime hotstar youtube premium icloud google one subscription membership gym",
    "Health": "pharmacy medicine apollo hospital doctor clinic lab test dentist medplus",
    "Education": "course udemy coursera book tuition fees college exam stationery",
}
CATEGORIES = list(SEED) + ["Other"]
MIN_CONFIDENCE = 0.14


def train(history: list[tuple[str, str]]):
    """history = [(description, category), ...]"""
    texts, labels = [], []
    for category, words in SEED.items():
        for word in words.split():
            texts.append(word)
            labels.append(category)
    for description, category in history:
        if category != "Other":
            texts.append(description)
            labels.append(category)
    model = make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
        LogisticRegression(C=10, max_iter=1000),
    )
    return model.fit(texts, labels)


def predict(model, description: str) -> str:
    # Text sharing no n-grams with the training data is unknown, not a guess.
    if model[0].transform([description]).nnz == 0:
        return "Other"
    probabilities = model.predict_proba([description])[0]
    best = probabilities.argmax()
    return str(model.classes_[best]) if probabilities[best] >= MIN_CONFIDENCE else "Other"
