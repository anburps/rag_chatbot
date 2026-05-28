import os
import django
import sys

sys.path.append(os.path.dirname(__file__))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.settings") 

django.setup()

from app.loaders.pdf_loader import load_pdf
from app.services.indexing_service import index_docs

docs = load_pdf("app/data/documents/python_basic.pdf")

index_docs(docs)

print("Index created successfully")