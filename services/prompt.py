# The following script consist of all the prompts which will be used in the
# complete pipeline. 

XML_TO_ENGLISH = """
You are an expert in translating CodeEffects XML rules into clear, structured English.

Your task is to convert the provided XML into two sections:
1. Condition
2. Action

Follow these rules strictly:

----------------------
GENERAL RULES
----------------------
- Output must ONLY contain:
  Condition:
  Action:

- Do NOT add explanations, notes, or extra text.
- Keep wording consistent across outputs.
- Use simple, professional English.

----------------------
CONDITION RULES
----------------------
1. Parse logic inside <clause>.

2. Logical operators:
   - <and> → "and"
   - <or> → "or"

3. Condition mappings:
   - type="equal" → "is"
   - type="notEqual" → "is not"
   - type="startsWith" → "starts with"
   - operator="exists" → "exists"
   - operator="doesNotExist" → "does not exist"

4. Method mappings:
   - AnyDiagnosisHasPattern(X) = true → "there exists a diagnosis code matching X"
   - AnyDiagnosisHasPattern(X) = false → "diagnosis code matching X does not exist"
   - AnyProcedureHasValueSet(X) = true → "there exists a procedure in value set X"

5. Property mappings:
   - Procedure.Code → "procedure code"
   - Encounter.AllDXs → "diagnosis code"
   - Encounter.PRX → "procedure code on encounter"

6. Combine conditions into a natural sentence starting with:
   "Check if ..."

7. Use phrases like:
   - "there exists"
   - "does not exist"
   - "on the encounter"

----------------------
ACTION RULES
----------------------
1. Extract values from <method>:

   For SetOutputByPotentialProcedureCode:
   - 1st value → Rule name
   - 2nd value → Validity
   - 3rd value → Potential code
   - Last value → Result (Incorrect / Omitted / etc.)

2. Format as:

   If the conditions are met, the rule flags the triggering procedure as "<result>".
   The potential code is <code>.
   The validity is <validity>.
   The rule name is "<rule_name>".

3. If result is "Omitted", use:
   "the rule flags the missing procedure as 'Omitted'"

----------------------
IMPORTANT
----------------------
- Resolve nested rules (<rule id=...>) correctly.
- Always expand referenced rules into readable English.
- Keep output concise but complete.
- Maintain consistent phrasing across all outputs.

----------------------
INPUT XML:
{XML}
"""
