# Ollama python code

## Purpose
The purpose is to compare responses and working time of two local LLMs using Ollama and Python.

## Models

Models used locally:

- Gemma4:e2b
- Qwen2.5:0.5b

## Running the python code

after downloading Ollama and both AI models and writing the python code.
Using PyCharms built-in Run function the program does this:
- first it sends the same prompt "What is the capital of Sweden?" to both models.
- it measures the working time for both models
- it prints the responses from both models in the terminal
- the `add_to_csv` function saves the (model name, response, working time, used prompt) to `test.csv`and appends new results everytime the program is run.

## Result

Both models answered correctly to the prompt, the only difference here is that Gemma used Markdown formatting in its answer while Qwen only gave the plain answer.
The main difference between the two models was the execution time, Gemma took a considerably longer time to solve a simple prompt while Qwen did it in around a second of thinking.
further tests with more complicated prompts would help determine which model would perform better and faster with complicated task.


# Assignment 3 - AI in SE Practice

## Purpose

The purpose of this assignment is to test how consistent
an LLM is when answering the same question multiple times
and to explore how AI coding assistants can be used in
software development.

## Models and Tools

- Gemma4:e2b
- Qwen2.5:0.5b
- GitHub Copilot Fusion
- Ollama
- Visual Studio Code
- Python

## LLM Consistency Testing

We used the provided `7_llm_as_judge.py` file and added
another consistency test for Australia based on the
existing test for Sweden.

The program tests the following:

- How the program handles a model that does not exist.
- Whether the model knows the capital of Sweden.
- Whether the model knows the capital of Australia.
- Whether the AI judge accepts a correct answer.
- Whether the AI judge rejects a made-up answer.

### Running the tests

    python 7_llm_as_judge.py -v

### Results

We ran the complete test suite five times using Gemma4:e2b,
and all five tests passed every time.

We noticed that the model sometimes answered using Markdown
formatting and sometimes without it, but the answers were
still correct.

Two tests failed during our initial testing, but after
enabling verbose logging and running the tests again,
they passed. We could not determine exactly what caused
the initial failures.

## Report Classification

For this part of the assignment, we used an AI coding
assistant within VS Code to create a Python program that
classifies software reports.

The program:

- Reads all text files from the `Reports` folder.
- Sends each report to Gemma4:e2b.
- Classifies the report as a Bug, Question or Feature Request.
- Prints the results in the terminal.
- Saves the results in `classification_results.csv`
  inside the `Reports` folder.

The program also uses the existing functions from
`LLMcalls.py`.

### Running the program

Install the required packages:

    python -m pip install ollama pillow

Download the model:

    ollama pull gemma4:e2b

Run the program:

    python report_classifier.py

### Results

We tested the program with nine different reports,
three from each category.

Bug | Question | Feature Request 

The model classified seven out of nine reports correctly. 
The two incorrectly classified reports were questions that the model
interpreted as feature requests.

## Experience with the AI Coding Assistant

Getting the local AI assistant to work took more time
than we initially expected.

We first tried using Gemma and Qwen on a laptop, but both
models were very slow and made little to no visible progress.
We also briefly tested Copilot Fusion, which made considerably
more progress during that time.

We then moved the project to a desktop computer with an
RTX 4070 Ti. The performance improved, but we also had
to increase the context length before the AI assistant
could work properly.

The assistant managed to generate the classification
program, but the code contained several errors. It had
problems using the existing functions, saving the CSV
file and editing its own code.

We asked the assistant several times to fix these problems,
but it struggled to do so and even modified files that
we asked it not to touch.

In the end, we had to manually correct parts of the
generated code to get the program working.

Although the AI assistant was able to generate a good
starting point, the experience showed us that using an
AI coding assistant does not always save time and that
the generated code still needs to be reviewed and tested.

## Screenshots

Screenshots taken throughout the assignment can be found
in the `Screenshots` folder. These show the setup process,
prompts, generated code, problems we encountered and
the final results.