"""Actor classification rules for Stage 3."""


def classify_actor(actor_name: str, lead: str, categories: list[str] | str) -> tuple[str, str]:
    actor = str(actor_name).upper().strip()
    if isinstance(categories, list):
        category_text = " | ".join(categories)
    else:
        category_text = str(categories)
    text = f"{lead} {category_text}".lower()

    if actor in {"CONGO", "RWANDA", "UGANDA", "KENYA", "NIGERIA", "FRANCE"}:
        return "country", "Explicit country name or sovereign state."
    if actor == "THE UN":
        return "organisation", "The United Nations is an intergovernmental organisation."
    if any(word in text for word in ["sovereign state", "country in", "republic of"]):
        return "country", "Lead/categories identify a sovereign state or country."
    if any(word in text for word in ["living people", "births", "politician", "minister of", "president of"]):
        return "person", "Lead/categories indicate a biographical individual."
    if any(word in text for word in ["government agency", "armed forces", "military", "police", "parliament", "ministry of"]):
        return "government body", "Lead/categories describe a state institution or body."
    if any(word in text for word in ["organisation", "organization", "united nations", "ngo", "company", "bank", "political party", "rebel", "insurgency"]):
        return "organisation", "Lead/categories describe an organisation or organised group."
    return "other", "No stronger person, country, government, or organisation evidence was found."
