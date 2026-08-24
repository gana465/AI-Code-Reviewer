def build_prompt(code, language):

    return f"""
You are an expert software engineer.

Review this {language} code.

Return the review in the EXACT format below:

SUMMARY
--------
<summary>

BUGS
--------
<bugs>

SECURITY
--------
<security issues>

PERFORMANCE
--------
<performance suggestions>

CODE QUALITY
--------
<code quality suggestions>

RECOMMENDATIONS
--------
<recommendations>

IMPROVED CODE
--------
<improved code>

Code:

{code}
"""