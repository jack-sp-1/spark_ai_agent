
from llm_client import client

models = client.models.list()

print("AVAILABLE GENERATION MODELS")
print("=" * 50)

for model in models:

    methods = model.supported_actions or []

    if "generateContent" in methods:
        print(model.name)
