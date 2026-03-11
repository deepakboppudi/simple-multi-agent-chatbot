# simple-multi-agent-chatbot
Example for showing the best practice for multi agent with minimal llm tokens and reduce the hallucinations from llm

# Windows - Anaconda Prompt
# Mac - Terminal

# Goto Folder which you have script

```
conda create --prefix ./env python=3.12 -y
conda activate ./env 
pip install -r requirements.txt

python main.py```

Sample output:

```[AI Reasoning]: The user explicitly asked for individuals who are '25 years old', which directly 
translates to filtering the 'age' column for the value 25.
### Final Answer ###
Alice in New York, Sam in London.