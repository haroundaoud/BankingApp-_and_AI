from dotenv import load_dotenv
load_dotenv()  # ⚠️ DOIT ÊTRE ICI, TOUT EN HAUT

from appwrite.client import Client
from appwrite.services.databases import Databases
import os

client = Client()
client.set_endpoint(os.getenv("APPWRITE_ENDPOINT"))
client.set_project(os.getenv("APPWRITE_PROJECT_ID"))
client.set_key(os.getenv("APPWRITE_API_KEY"))

databases = Databases(client)
print("ENDPOINT =", os.getenv("APPWRITE_ENDPOINT"))
print("PROJECT =", os.getenv("APPWRITE_PROJECT_ID"))
print("KEY =", os.getenv("APPWRITE_API_KEY")[:6], "****")
