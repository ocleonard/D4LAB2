__import__("pysqlite3") 
import sys 
sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

import streamlit as st
from utils.layout import page_config
from utils.ai_inference import gpt4o_inference_with_search, gpt4o_inference
from utils.chroma_db import initialise_persistent_chromadb_client_and_collection, add_document_chunk_to_chroma_collection, query_chromadb_collection

page_config()
