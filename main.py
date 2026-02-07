import json

def read_fnol_file(filename):
    with open(filename, "r") as file:
        return file.read()

def extract_claim_details(fnol_text):
    details = {}
    for line in fnol_text.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            details[key.strip()] = value.strip()
    return details

def main():
    fnol_text = read_fnol_file("sample_fnol.txt")
    claim_details = extract_claim_details(fnol_text)

    mandatory_fields = [
        "Policy Number",
        "Policyholder Name",
        "Effective Dates",
        "Date",
        "Time",
        "Location",
        "Description",
        "Claimant",
        "Contact Details",
        "Asset Type",
        "Asset ID",
        "Estimated Damage",
        "Claim Type",
        "Attachments",
        "Initial Estimate"
    ]

    missing_fields = []
    for field in mandatory_fields:
        if field not in claim_details:
            missing_fields.append(field)

    description = claim_details.get("Description", "").lower()
    claim_type = claim_details.get("Claim Type", "").lower()
    damage_cost = int(claim_details.get("Estimated Damage Cost", "0"))

    if any(word in description for word in ["fraud", "inconsistent", "staged"]):
        route = "Investigation Flag"
        reasoning = "Suspicious keywords detected in description"

    elif claim_type == "injury":
        route = "Specialist Queue"
        reasoning = "Injury-related claim requires specialist handling"

    elif missing_fields:
        route = "Manual Review"
        reasoning = "Mandatory fields are missing"

    elif damage_cost < 25000:
        route = "Fast-track"
        reasoning = "Estimated damage below fast-track threshold"

    else:
        route = "Manual Review"
        reasoning = "Estimated damage exceeds fast-track threshold"

    result = {
        "extractedFields": claim_details,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reasoning
    }

    print(json.dumps(result, indent=4))

if __name__ == "__main__":
    main()