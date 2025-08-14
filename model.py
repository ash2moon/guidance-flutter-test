import sys

from guidance.models import Transformers

try:
    lm = Transformers("google/gemma-3n-e2b-it")
except Exception as e:
    print(f"Error configuring model: {e}")
    sys.exit(1)