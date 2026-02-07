Insurance Claims Agent – Assessment Submission

Project Over view:
This project processes a First Notice of Loss (FNOL) text file to extract insurance claim details.
Based on defined routing rules, the system determines how the claim should be processed.

Files Included:
sample_fnol.txt : Contains sample insurance claim information.
main.py : Python script that reads the FNOL file, extracts available claim details, identifies missing mandatory fields, and applies routing  rules.
README.md : Project documentation and execution instructions.

Routing Logic :
1.The claim is routed based on the following rules (in priority order):
2.If the claim description contains keywords such as “fraud”, “inconsistent”, or “staged”, it is flagged for Investigation.
3.If the Claim Type is injury, the claim is routed to the Specialist Queue.
4.If any mandatory field is missing, the claim is routed for Manual Review.
5.If the Estimated Damage Cost is less than 25,000, the claim is routed for Fast-track processing.
6.All other cases are routed for Manual Review.

Approach
1 Read the FNOL text file line by line.
2.Extract available claim fields using string parsing.
3.Compare extracted data against mandatory fields.
4.Apply routing rules in priority order.
5.Generate a structured JSON output with routing decision and reasoning.

How to Run:
python main.py
