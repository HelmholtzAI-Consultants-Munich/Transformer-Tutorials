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
|xx:xx - xx:xx| xxx |
|xx:xx - xx:xx|	xxx|
|xx:xx - xx:xx| xxx |
|12:00 - 13:00| Lunch Break|
|xx:xx - xx:xx| xxx |
|xx:xx - xx:xx| xxx|
|xx:xx - xx:xx|	xxx |

## Mentors

- **TBD**

## Course Material

| Notebook | Topic | Colab |
|---|---|---|
| [1-Tutorial_Transformer_Model](1-Tutorial_Transformer_Model.ipynb) | The transformer architecture, step by step | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HelmholtzAI-Consultants-Munich/Transformer-Tutorials/blob/2026-HIDA-Autumn/1-Tutorial_Transformer_Model.ipynb) |
| [2-Tutorial_Transformer_Finetuning](2-Tutorial_Transformer_Finetuning.ipynb) | Fine-tuning a pretrained BERT model for sentiment analysis (solutions in `2-Tutorial_Transformer_Finetuning_Solutions`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HelmholtzAI-Consultants-Munich/Transformer-Tutorials/blob/2026-HIDA-Autumn/2-Tutorial_Transformer_Finetuning.ipynb) |
| [3-Tutorial_Attention_Maps_Rollout_Flow](3-Tutorial_Attention_Maps_Rollout_Flow.ipynb) | Attention maps, attention rollout and attention flow | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HelmholtzAI-Consultants-Munich/Transformer-Tutorials/blob/2026-HIDA-Autumn/3-Tutorial_Attention_Maps_Rollout_Flow.ipynb) |
| [4-Tutorial_SHAP_Text](4-Tutorial_SHAP_Text.ipynb) | SHAP for text | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HelmholtzAI-Consultants-Munich/Transformer-Tutorials/blob/2026-HIDA-Autumn/4-Tutorial_SHAP_Text.ipynb) |
| [5a-Tutorial_LRP_Text](5a-Tutorial_LRP_Text.ipynb) | Layer-wise Relevance Propagation (LRP) for text | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HelmholtzAI-Consultants-Munich/Transformer-Tutorials/blob/2026-HIDA-Autumn/5a-Tutorial_LRP_Text.ipynb) |
| [5b-Tutorial_AttnLRP_Text](5b-Tutorial_AttnLRP_Text.ipynb) | Attention-aware LRP (AttnLRP) for text | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HelmholtzAI-Consultants-Munich/Transformer-Tutorials/blob/2026-HIDA-Autumn/5b-Tutorial_AttnLRP_Text.ipynb) |

## Requirements and Setup

This course assumes you have minimal experience running Python and Machine Learning Frameworks like PyTorch and sklearn.

The notebooks can either be executed locally or directly in the browser using the **Open in Colab** button. Running the notebooks in Colab does not require any installation, but a Google account is needed.

To run the notebooks locally, we use [uv](https://docs.astral.sh/uv/) to set up Python and install the packages. If you don't have uv yet, install it (see the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/) for other options):

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then clone the `2026-HIDA-Autumn` branch of the repository:

```bash
git clone --depth 1 --branch 2026-HIDA-Autumn https://github.com/HelmholtzAI-Consultants-Munich/Transformer-Tutorials.git
cd Transformer-Tutorials
```

Create a virtual environment with **Python 3.13** (the same version as Google Colab). If Python 3.13 is not installed on your computer, uv downloads it for you:

```bash
uv venv --python 3.13
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Install the requirements (one file for all notebooks):

```bash
uv pip install -r requirements.txt
```

Finally, start Jupyter from the activated environment and open the notebooks:

```bash
jupyter lab
```

## Code of Conduct

Participants are expected to follow our code of conduct. In order to have a nice and collaborative environment, please follow these rules:

- respect the others
- turn camera on (if possible)
- mic turned off unless you want to speak/ask questions
- raise your hand to ask question or type them in the chat.

If you have any issues that you don’t want to share, send a private message to one of the mentors.

## Contributions

Comments and input are very welcome! If you have a suggestion or think something should be changed, please open an issue, submit a pull request or send an email to [Lisa Barros de Andrade e Sousa](mailto:lisa.barros@helmholtz-munich.de) or [Donatella Cea](mailto:donatella.cea@helmholtz-munich.de).

All content is publicly available under the Creative Commons Attribution License: https://creativecommons.org/licenses/by/4.0/
