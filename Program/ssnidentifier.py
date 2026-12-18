# This will be where the file will be taken in from fileconverter.py to examine it for possible social security numbers and output what value it identified, and where it identified it. It will not be precise.
import numpy as np
import math
import statistics
import re
import nltk
nltk.download('punkt_tab')
from nltk.tokenize import word_tokenize
import string
