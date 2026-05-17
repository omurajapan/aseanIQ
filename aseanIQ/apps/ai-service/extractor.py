from transformers import pipeline

ner_pipeline = pipeline(
    "token-classification",
    model="xlm-roberta-large-finetuned-construction"
)


def extract_project_entities(text: str):
    entities = ner_pipeline(text)

    structured = {
        "project_name": None,
        "budget": None,
        "materials": [],
        "dates": []
    }

    for entity in entities:
        label = entity["entity"]
        value = entity["word"]

        if label == "PROJECT_NAME":
            structured["project_name"] = value

        elif label == "BUDGET":
            structured["budget"] = value

        elif label == "MATERIAL":
            structured["materials"].append(value)

    return structured
