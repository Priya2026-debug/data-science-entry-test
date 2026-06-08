prompt_a = """
I am a marketing manager at a retail company and we have just finished 
a three-month campaign. My team has collected customer feedback through 
an online survey and we now have about 500 responses stored in a 
spreadsheet. Each response includes the customer's age group, the 
product they purchased, their satisfaction rating from 1 to 5, and a 
short written comment. I need to present the findings to our CEO next 
Friday in a way that is easy to understand. Can you analyse this data 
for me, highlight which age groups and products have the lowest 
satisfaction scores, identify the most common complaints from the 
written comments, and summarise everything in a short paragraph I can 
use as an executive summary?
"""

prompt_b = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from a 3-month campaign.
Data: 500 responses containing age group, product purchased, 
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise findings in an executive summary paragraph.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon.
"""


# Task 1
# Read both prompts above carefully, then answer the questions below as comments.

# Q8a: Which prompt do you think will get a better response from an AI?
# Your answer: Prompt B, because it is more structured and provides clear instructions for the AI to follow. 

# Q8b: Give TWO reasons to support your choice.
# Your answer (Reason 1):Prompt B clearly defines the role of the AI, Steps it should perform, in the preferred order 
# Your answer (Reason 2):Prompt B also explains specifically who will use the summary and how it should be written

# Q8c: What is ONE strength of the prompt you did NOT choose?
# Your answer: Prompt A adds another information that the data input will be in the form of a spreadsheet. Also from Promt A the final summary should be in the way that is written by a marketting manager, which is more specific than the one in Prompt B.

# Task 2
# Rewrite either prompt by borrowing ONE element from the other
# to make it stronger. Explain what you borrowed and why.
# Your answer: I borrowed the information about the data being stored in a spreadsheet from Prompt A and added it to Prompt B. This provides the AI with a clearer understanding of the data format it will be working with.

prompt_b = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from a 3-month campaign.
Data: 500 responses containing age group, product purchased, 
satisfaction rating (1-5), and written comments.
Data Format: The data is stored in a spreadsheet.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise findings in an executive summary paragraph as written by a marketing manager.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon.
"""