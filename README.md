# Introduction to Explainable AI for Transformers

This half-day course provides an introduction to Explainable AI (XAI) for transformer models in natural language processing (NLP). The course focuses on text classification and uses DistilBERT as a running example to introduce explainability methods ranging from attention-based visualizations to architecture-aware attribution techniques. While the practical sessions focus on text-based transformers, many of the explainability principles discussed in the course are relevant to other transformer architectures and applications. The course combines alternating theoretical sessions and hands-on exercises.

The course aims to provide participants with a practical understanding of explainability methods for transformer-based models. After a brief introduction to the transformer architecture, participants will explore both model-agnostic and transformer-specific explainability techniques. Starting from attention-based visualizations (raw attention, attention rollout, and attention flow), the course discusses why attention alone is not sufficient as an explanation. It then introduces additional attribution methods, including gradient-based approaches, SHAP, and architecture-aware techniques such as Layer-wise Relevance Propagation (LRP). Throughout the course, participants will learn how to critically evaluate explanations, understand the assumptions underlying different methods, and recognize their strengths and limitations in practice.


[Course Page](https://www.helmholtz-hida.de/en/discover-hida/helmholtz-information-data-science-framework/data-science-course-portfolio/introduction-to-explainable-ai-for-transformers/)

## Venue
The course will be fully online:  

[Zoom Link](https://zoom.us/j/96018375948?pwd=6YF1gAzSTp59U7ppNKDbx7UeoIutqZ.1)  
Meeting-ID: 960 1837 5948  
Kenncode: 080515

## Schedule at a glance

#### Day 1 - XAI for Transformers

|    Time     |       Session       |
|-------------|---------------------|
|10:00 - 10:30| Welcome and Intro |
|10:30 - 12:00| Transformers and Fine-tuning ([1-Tutorial_Transformer_Model](1-Tutorial_Transformer_Model.ipynb)) |
|12:00 - 13:00| Lunch Break |
|13:00 - 14:00| Attention ([2-Tutorial_Attention_Maps_Rollout_Flow](2-Tutorial_Attention_Maps_Rollout_Flow.ipynb)) |
|14:00 - 15:00| SHAP ([3-Tutorial_SHAP_Text](3-Tutorial_SHAP_Text.ipynb)) |
|15:00 - 15:50| LRP ([4a-Tutorial_LRP_Text](4a-Tutorial_LRP_Text.ipynb), [4b-Tutorial_AttnLRP_Text](4b-Tutorial_AttnLRP_Text.ipynb)) |
|15:50 - 16:00| Wrap-up |

## Mentors

- Dr. Lisa Barros de Andrade e Sousa, Helmholtz Munich
- Dr. Marcella Astrid, Helmholtz Munich
- Dr. Donatella Cea, Helmholtz Munich
- Dr. Sabrina Benassou, Forschungszentrum Jülich
- Dr. Corrado Pancotti, University of Turin
- Haider Khan, Helmholtz Munich

## Requirements and Setup

This course assumes you have minimal experience running Python and Machine Learning Frameworks like PyTorch and sklearn.

It is possible to either create an environment and install all the necessary packages locally (using the requirements.txt file) or to execute the notebooks in the browser, by clicking the 'Open in Colab' button. This second option doesn't require any further installation, but the user must have access to a Google account.

If you prefer to run the notebooks on your device, create a virtual environment using the requirements.txt file:
```
conda create -n xai-transformers python=3.13
conda activate xai-transformers
pip install -r requirements.txt
```

Once your environment is created, clone the `2026-HIDA-Autumn` branch of the repo using the following command:

```
git clone --depth 1 --branch 2026-HIDA-Autumn https://github.com/HelmholtzAI-Consultants-Munich/Transformer-Tutorials.git
```

## Code of Conduct

Participants are expected to follow our code of conduct. In order to have a nice and collaborative environment, please follow these rules:

- respect each other
- turn camera on (if possible)
- mic turned off unless you want to speak/ask questions
- raise your hand to ask questions or type them in the chat

If you have any issues that you don’t want to share, send a private message to one of the mentors.

## Contributions

Comments and input are very welcome! If you have a suggestion or think something should be changed, please open an issue, submit a pull request or send an email to [Lisa Barros de Andrade e Sousa](mailto:lisa.barros@helmholtz-munich.de) or [Donatella Cea](mailto:donatella.cea@helmholtz-munich.de).

All content is publicly available under the Creative Commons Attribution License: https://creativecommons.org/licenses/by/4.0/
