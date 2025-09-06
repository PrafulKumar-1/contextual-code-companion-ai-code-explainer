import nltk
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

def preprocess_text(text):
    """
    Preprocesses the input text by removing special characters,
    converting to lowercase, and removing stop words.
    """
    text = re.sub(r'[^\w\s]', '', text)
    text = text.lower()
    stop_words = set(stopwords.words('english'))
    word_tokens = word_tokenize(text)
    filtered_text = [w for w in word_tokens if not w in stop_words]
    return " ".join(filtered_text)

def create_code_explanation_system(code_snippet, comments):
    """
    Creates a question-answering system that explains code snippets
    based on the code and provided comments.
    """

    # Combine code and comments into a single context
    context = code_snippet + " " + comments

    # Preprocess the context
    processed_context = preprocess_text(context)

    # Create a TF-IDF vectorizer
    vectorizer = TfidfVectorizer()
    vectorizer.fit([processed_context])

    def answer_question(question):
        """
        Answers a question based on the context.
        """
        # Preprocess the question
        processed_question = preprocess_text(question)

        # Vectorize the question and context
        question_vector = vectorizer.transform([processed_question])
        context_vector = vectorizer.transform([processed_context])

        # Calculate cosine similarity
        similarity_score = cosine_similarity(question_vector, context_vector)[0][0]

        if similarity_score > 0.1:  # Adjust threshold as needed
            return "Answer: The code and comments suggest the following: " + question
        else:
            return "Answer: I'm sorry, I cannot answer the question based on the provided code and comments."

    return answer_question

# Example usage
code_snippet = """
def calculate_sum(a, b):
    # This function calculates the sum of two numbers.
    return a + b

# Example usage:
result = calculate_sum(5, 3)
print(result)
"""

comments = """
The calculate_sum function takes two arguments, a and b, and returns their sum.
The example usage shows how to call the function with two numbers and print the result.
"""

# Create the code explanation system
answer_question = create_code_explanation_system(code_snippet, comments)

# Ask some questions
print(answer_question("What does the calculate_sum function do?"))
print(answer_question("What are the inputs to calculate_sum?"))
print(answer_question("What is the result of calculate_sum(5, 3)?"))
print(answer_question("What is the meaning of life?")) # Unrelated question