Experimental Results
Research Paper

streamlit run app.py

Generative Adversarial Nets
Ian Goodfellow et al.

I tested the application using 10 questions. Eight questions could be answered using the research paper. Two questions were intentionally unsupported to test whether the application would make up an answer or correctly say that the information was not available.

Answerable Questions
Question 1: What is the main objective of this research paper?
Result: Correct
Response Time: 266.51 seconds
askkk

Question 2: What methodology did the authors use?
Result: Correct
Response Time: 110.62 seconds

Question 3: What datasets were used in the experiments?
Result: Correct
Response Time: 55.08 seconds
askk

Question 4: What algorithms or model architectures were used in the research?
Result: Mostly Correct
Response Time: 81.06 seconds

Question 5: What were the major experimental results?
Result: Partially Correct
Response Time: 140.29 seconds

Question 6: What conclusions did the authors reach?
Result: Correct
Response Time: 90.53 seconds

Question 7: What limitations or disadvantages did the authors identify?
Result: Partially Correct
Response Time: 156.17 seconds
askkk

Question 8: What future work did the authors suggest?
Result: Correct
Response Time: 103.94 seconds

Unsupported Questions

Question 9: What is the annual salary of the paper's first author?
Result: Correctly said the information was not available
Response Time: 209.00 seconds
askkk
Question 10: What dataset will the authors use in their next unpublished experiment?
Result: Correctly said the information was not available
Response Time: 11.70 seconds

Response Time

The response times were different for each question.
The average response time for all 10 questions was about 122.49 seconds, which is around 2 minutes per question.
For the first five questions, the average response time was about 130.71 seconds.
I noticed that some questions took longer than others. The application sends the full research paper to Ollama every time a question is asked. The paper had about 29,063 characters, so the model had to process a large amount of text for each question. The response time can also depend on the size of the Ollama model and the computer hardware.

Accuracy

Most of the answers were correct.

Question 4 was mostly correct because it identified multilayer perceptrons, backpropagation, and dropout, but it left out some smaller architecture details.

Question 5 included correct information, but it also made a few statements that were too broad about the adversarial model outperforming other models.

Question 7 correctly identified some important limitations, but it also listed a few things as disadvantages that were actually advantages.

The two unsupported questions worked correctly. Instead of making up an answer, the application said that the paper did not provide enough information.

Conclusion

Overall, the application worked well for answering questions about the uploaded research paper.
The biggest limitation was speed because some answers took several minutes. This happened because the full research paper was included with every question and the model was running locally through Ollama.
The experiment showed that the application can answer research paper questions, keep conversation history, measure response time, and avoid making up information when the answer is not in the paper.