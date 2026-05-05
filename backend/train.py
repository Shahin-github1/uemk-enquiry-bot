import joblib
from chatbot_module import data, preprocess_text
from collections import defaultdict
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score

def train_model():
    # Set global random seed for consistency
    random.seed(42)

    # Convert the dataset into a dictionary grouped by category
    category_dict = defaultdict(list)
    for query, category, response in data:
        category_dict[category].append((query, category, response))

    # Balance the dataset by oversampling categories with fewer instances
    max_instances = max(len(instances) for instances in category_dict.values())
    balanced_data = []
    for category, instances in category_dict.items():
        instances = instances * (max_instances // len(instances))
        instances += random.sample(instances, max_instances % len(instances))
        balanced_data.extend(instances)

    # Load and preprocess data
    X, y, responses = zip(*balanced_data)
    X = [preprocess_text(query) for query in X]

    # Split the dataset into training and testing sets with stratified sampling
    X_train, X_test, y_train, y_test, responses_train, responses_test = train_test_split(
        X, y, responses, test_size=0.2, stratify=y, random_state=42
    )

    # Create mapping from category to response
    category_to_response = {cat: resp for cat, resp in zip(y_train, responses_train)}

    # Define the RandomForest model with controlled parameters for reproducibility
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", RandomForestClassifier(n_estimators=100, max_depth=None, random_state=42))
    ])

    # Set up cross-validation with fixed splits for consistent results
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    # Perform GridSearchCV with only the fixed RandomForest model
    print("Training model...")
    grid = GridSearchCV(pipeline, param_grid={}, cv=cv, scoring="f1_weighted")
    grid.fit(X_train, y_train)

    # Evaluate on the test set
    predictions = grid.best_estimator_.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print("\nFinal Evaluation Metrics:")
    print(f"Accuracy: {accuracy:.4f}")

    # Save the best model and mapping
    best_model = grid.best_estimator_
    joblib.dump((best_model, category_to_response), "model.pkl")
    print("Model saved to model.pkl")

if __name__ == "__main__":
    import nltk
    # download punkt and stopwords if not downloaded
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')
    train_model()
