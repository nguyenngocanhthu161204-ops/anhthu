import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

#Input text 
text = ("Hello, I’m banana. I’m a student at Huflit University. My email is anhthu123@gmail.com")
print("ORIGINAL TEXT:\n", text)
print("-" *60)


