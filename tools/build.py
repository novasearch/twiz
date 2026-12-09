#!/usr/bin/env python3
"""Generates the static site (HTML + placeholder teasers) from the data below.

Run from anywhere:  python3 tools/build.py
Edit PUBS / page text here, rebuild, commit the generated files.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
E = html.escape

# Set to the final public address (e.g. "https://user.github.io/repo") so social previews work.
SITE_URL = "https://novasearch.github.io/twiz"
DEFAULT_DESC = "TWIZ: multimodal conversational task assistant from NOVA University Lisbon for the Alexa Prize TaskBot Challenge."

AMAZON = "https://www.amazon.science/alexa-prize/proceedings/twiz-the-wizard-of-multimodal-conversational-stimulus"

# --------------------------------------------------------------------------
# Publication data. Abstracts are copied from arXiv / OpenAlex records.
# `img` is a file in assets/img (a figure cropped from the paper) or None for
# papers whose PDF is not openly downloadable (placeholder card is generated).
# --------------------------------------------------------------------------
PUBS = [
    dict(
        slug="twiz-v2", group="system", year=2023, edition="TWIZ-v2",
        title="TWIZ-v2: The Wizard of Multimodal Conversational-Stimulus",
        authors="Rafael Ferreira, Diogo Tavares, Diogo Silva, Rodrigo Valério, João Bordalo, Inês Simões, Vasco Ramos, David Semedo, João Magalhães",
        venue="Alexa Prize TaskBot Challenge 2 Proceedings, 2023",
        gist="The full system report for the second edition: architecture, creative cooking, video navigation by voice and TWIZ-LLM.",
        abstract="In this report, we describe the vision, challenges, and scientific contributions of the Task Wizard team, TWIZ, in the Alexa Prize TaskBot Challenge 2022. Our vision, is to build TWIZ bot as an helpful, multimodal, knowledgeable, and engaging assistant that can guide users towards the successful completion of complex manual tasks. To achieve this, we focus our efforts on three main research questions: (1) Humanly-Shaped Conversations, by providing information in a knowledgeable way; (2) Multimodal Stimulus, making use of various modalities including voice, images, and videos; and (3) Zero-shot Conversational Flows, to improve the robustness of the interaction to unseen scenarios. TWIZ is an assistant capable of supporting a wide range of tasks, with several innovative features such as creative cooking, video navigation through voice, and the robust TWIZ-LLM, a Large Language Model trained for dialoguing about complex manual tasks. Given ratings and feedback provided by users, we observed that TWIZ bot is an effective and robust system, capable of guiding users through tasks while providing several multimodal stimuli.",
        img="twiz-v2-screens.png", cap="TWIZ screens: welcome, search results, \"What's in your fridge?\", ingredients, task step and video dialogue.",
        links=[("Amazon Science", AMAZON), ("arXiv", "https://arxiv.org/abs/2310.02118"),
               ("PDF", "https://cdn.amazon.science/36/1b/ca7e040f40bda9f621c75ee8e47c/new-twiz-tb2-final-2023.pdf")],
    ),
    dict(
        slug="twiz-v1", group="system", year=2022, edition="TWIZ",
        title="TWIZ: A Conversational Task Wizard with Multimodal Curiosity-Exploration",
        authors="Rafael Ferreira, Diogo Tavares, Diogo Silva, Frederico Vicente, Mariana Bonito, Gustavo Gonçalves, Rui Margarido, Paula Figueiredo, Helder Rodrigues, David Semedo, João Magalhães",
        venue="Alexa Prize TaskBot Challenge 1 Proceedings, 2022",
        gist="The full system report for the first edition: robust dialogue, task grounding, immersive multimodal guidance and curiosities that keep users engaged.",
        abstract="This paper describes the vision, scientific contributions, and technical details of the Task Wizard (TWIZ) team's participation in the Alexa TaskBot Challenge 2021. Our bot design envisions the support of an engaging experience, where users are guided through multimodal conversations, towards the successful completion of the selected task. This is achieved through four key principles: a) robust dialog interaction, by making core dialog components (utterance processing, dialog manager, and response generator) tailored for an in-the-wild setting, b) effective and conversational task grounding, c) delivery of an immersive multimodal task guiding experience, and d) engagement maximization and user cognitive stimuli. In the following sections, we present the proposed methods to tackle each one of these principles, leading to a novel multimodal curiosity-exploration task guiding conversational assistant, that manages to balance user engagement and cognitive load, while guiding users through complex tasks.",
        img="twiz-v1-architecture.png", cap="TWIZ's components architecture.",
        links=[("Amazon Science", "https://www.amazon.science/alexa-prize/proceedings/twiz-a-conversational-task-wizard-with-multimodal-curiosity-exploration"),
               ("PDF", "https://cdn.amazon.science/4e/15/8910b0f242c5a24c97362fa32d4d/twiz-a-conversational-task-wizard-with-multimodal-curiosity-exploration.pdf")],
    ),
    dict(
        slug="twiz", group="system", year=2022, edition="TWIZ",
        title="TWIZ: The Multimodal Conversational Task Wizard",
        authors="Rafael Ferreira, Diogo Silva, Diogo Tavares, Frederico Vicente, Mariana Bonito, Gustavo Gonçalves, Rui Margarido, Paula Figueiredo, Helder Rodrigues, David Semedo, João Magalhães",
        venue="ACM Multimedia 2022 (demo)",
        gist="Introduces the first TWIZ, a multimodal assistant that guides users through recipes and DIY tasks.",
        abstract="This paper introduces TWIZ, a multimodal conversational task wizard that supports an engaging experience, where users are guided through a multimodal conversation, towards the successful completion of recipes and DIY tasks. TWIZ leverages DIY task guides and Recipe sources, as well as dialog AI-based methods to deliver a rich, compelling, and engaging experience when guiding users through complex manual tasks. TWIZ participated in the Amazon Alexa Prize Taskbot 2021.",
        img="twiz-demo.png", cap="TWIZ screens: recipe suggestions, task overview and a recipe step.",
        links=[("DOI", "https://doi.org/10.1145/3503161.3547741")],
    ),
    dict(
        slug="plan-llm", group="research", year=2024, edition=None,
        title="Plan-Grounded Large Language Models for Dual Goal Conversational Settings",
        authors="Diogo Glória-Silva, Rafael Ferreira, Diogo Tavares, David Semedo, João Magalhães",
        venue="EACL 2024",
        gist="PlanLLM: an LLM that follows a procedural plan, takes the initiative and keeps guardrails while the user asks questions.",
        abstract="Training Large Language Models (LLMs) to follow user instructions has been shown to supply the LLM with ample capacity to converse fluently while being aligned with humans. Yet, it is not completely clear how an LLM can lead a plan-grounded conversation in mixed-initiative settings where instructions flow in both directions of the conversation, i.e. both the LLM and the user provide instructions to one another. In this paper, we tackle a dual goal mixed-initiative conversational setting where the LLM not only grounds the conversation on an arbitrary plan but also seeks to satisfy both a procedural plan and user instructions. The LLM is then responsible for guiding the user through the plan and, at the same time, adapting to new circumstances, answering questions, and activating safety guardrails when needed. We propose a novel LLM that grounds the dialogue on a procedural plan, can take the dialogue initiative, and enforces guardrails on the system's behavior, while also improving the LLM's responses to unexpected user behavior. Experiments in controlled settings and with real users show that the best-performing model, which we call PlanLLM, achieves a 2.1x improvement over a strong baseline. Moreover, experiments also show good generalization to unseen domains.",
        img="plan-llm.png", cap="A dual goal conversational setting: the user performs a manual task while an LLM assistant guides them.",
        links=[("DOI", "https://doi.org/10.18653/v1/2024.eacl-long.77"), ("arXiv", "https://arxiv.org/abs/2402.01053"), ("Model", "https://huggingface.co/NOVA-vision-language/PlanLLM")],
    ),
    dict(
        slug="show-and-guide", group="research", year=2024, edition=None,
        title="Show and Guide: Instructional-Plan Grounded Vision and Language Model",
        authors="Diogo Glória-Silva, David Semedo, João Magalhães",
        venue="EMNLP 2024",
        gist="MM-PlanLLM, a multimodal LLM that guides users through instructional plans using text and images, retrieving video moments and generating steps from a photo of the user's progress.",
        abstract="Guiding users through complex procedural plans is an inherently multimodal task in which having visually illustrated plan steps is crucial to deliver an effective plan guidance. However, existing works on plan-following language models (LMs) often are not capable of multimodal input and output. In this work, we present MM-PlanLLM, the first multimodal LLM designed to assist users in executing instructional tasks by leveraging both textual plans and visual information. Specifically, we bring cross-modality through two key tasks: Conversational Video Moment Retrieval, where the model retrieves relevant step-video segments based on user queries, and Visually-Informed Step Generation, where the model generates the next step in a plan, conditioned on an image of the user's current progress. MM-PlanLLM is trained using a novel multitask-multistage approach, designed to gradually expose the model to multimodal instructional-plans semantic layers, achieving strong performance on both multimodal and textual dialogue in a plan-grounded setting. Furthermore, we show that the model delivers cross-modal temporal and plan-structure representations aligned between textual plan steps and instructional video moments.",
        img="show-and-guide.png", cap="Example of a plan-grounded multimodal dialogue with MM-PlanLLM.",
        links=[("DOI", "https://doi.org/10.18653/v1/2024.emnlp-main.1191"), ("Code", "https://github.com/dmgcsilva/mmplanllm")],
    ),
    dict(
        slug="user-simulation", group="research", year=2024, edition=None,
        title="Multi-trait User Simulation with Adaptive Decoding for Conversational Task Assistants",
        authors="Rafael Ferreira, David Semedo, João Magalhães",
        venue="Findings of EMNLP 2024",
        gist="mTAD: simulate diverse users by mixing trait-specific language models at decoding time, with no extra fine-tuning.",
        abstract="Conversational systems must be robust to user interactions that naturally exhibit diverse conversational traits. Capturing and simulating these diverse traits coherently and efficiently presents a complex challenge. This paper introduces Multi-Trait Adaptive Decoding (mTAD), a method that generates diverse user profiles at decoding-time by sampling from various trait-specific Language Models (LMs). mTAD provides an adaptive and scalable approach to user simulation, enabling the creation of multiple user profiles without the need for additional fine-tuning. By analyzing real-world dialogues from the Conversational Task Assistant (CTA) domain, we identify key conversational traits and developed a framework to generate profile-aware dialogues that enhance conversational diversity. Experimental results validate the effectiveness of our approach in modeling single-traits using specialized LMs, which can capture less common patterns, even in out-of-domain tasks. Furthermore, the results demonstrate that mTAD is a robust and flexible framework for combining diverse user simulators.",
        img="user-simulation.png", cap="Multi-trait Adaptive Decoding (mTAD) combining two specialised trait simulators.",
        links=[("DOI", "https://doi.org/10.18653/v1/2024.findings-emnlp.945"), ("arXiv", "https://arxiv.org/abs/2410.12891"), ("Code", "https://github.com/rafaelhferreira/mtad_cta")],
    ),
    dict(
        slug="task-segmentation", group="research", year=2023, edition=None,
        title="Grounded Complex Task Segmentation for Conversational Assistants",
        authors="Rafael Ferreira, David Semedo, João Magalhães",
        venue="SIGDIAL 2023",
        gist="Turns web recipes into steps of the right length and complexity for a voice conversation; 86% of evaluated tasks improved.",
        abstract="Following complex instructions in conversational assistants can be quite daunting due to the shorter attention and memory spans when compared to reading the same instructions. Hence, when conversational assistants walk users through the steps of complex tasks, there is a need to structure the task into manageable pieces of information of the right length and complexity. In this paper, we tackle the recipes domain and convert reading structured instructions into conversational structured ones. We annotated the structure of instructions according to a conversational scenario, which provided insights into what is expected in this setting. To computationally model the conversational step's characteristics, we tested various Transformer-based architectures, showing that a token-based approach delivers the best results. A further user study showed that users tend to favor steps of manageable complexity and length, and that the proposed methodology can improve the original web-based instructional text. Specifically, 86% of the evaluated tasks were improved from a conversational suitability point of view.",
        img="task-segmentation.png", cap="Differences between web-based and dialogue-suited recipes: density of tokens, verbs and nouns per step.",
        links=[("DOI", "https://doi.org/10.18653/v1/2023.sigdial-1.4"), ("arXiv", "https://arxiv.org/abs/2309.11271"),
               ("Code", "https://github.com/rafaelhferreira/grounded_task_segmentation_cta")],
    ),
    dict(
        slug="rating-prediction", group="research", year=2023, edition=None,
        title="Rating Prediction in Conversational Task Assistants with Behavioral and Conversational-Flow Features",
        authors="Rafael Ferreira, David Semedo, João Magalhães",
        venue="SIGIR 2023",
        gist="TB-Rater predicts user ratings from real Alexa TaskBot conversations by combining conversational-flow and behavioural features.",
        abstract="Predicting the success of Conversational Task Assistants (CTA) can be critical to understand user behavior and act accordingly. In this paper, we propose TB-Rater, a Transformer model which combines conversational-flow features with user behavior features for predicting user ratings in a CTA scenario. In particular, we use real human-agent conversations and ratings collected in the Alexa TaskBot challenge, a novel multimodal and multi-turn conversational context. Our results show the advantages of modeling both the conversational-flow and behavioral aspects of the conversation in a single model for offline rating prediction. Additionally, an analysis of the CTA-specific behavioral features brings insights into this setting and can be used to bootstrap future systems.",
        img="rating-prediction.png", cap="A low-rated interaction between a user and a conversational task assistant.",
        links=[("DOI", "https://doi.org/10.1145/3539618.3592048"), ("arXiv", "https://arxiv.org/abs/2309.11307"), ("Code", "https://github.com/rafaelhferreira/cta_rating_prediction")],
    ),
    dict(
        slug="zero-shot-dst", group="research", year=2023, edition=None,
        title="Learning to Ask Questions for Zero-shot Dialogue State Tracking",
        authors="Diogo Tavares, David Semedo, Alexander Rudnicky, João Magalhães",
        venue="SIGIR 2023",
        gist="Zero-shot dialogue state tracking framed as question generation plus question answering, with no slot annotations.",
        abstract="We present a method for performing zero-shot Dialogue State Tracking (DST) by casting the task as a learning-to-ask-questions framework. The framework learns to pair the best question generation (QG) strategy with in-domain question answering (QA) methods to extract slot values from a dialogue without any human intervention. A novel self-supervised QA pretraining step using in-domain data is essential to learn the structure without requiring any slot-filling annotations. Moreover, we show that QG methods need to be aligned with the same grammatical person used in the dialogue. Empirical evaluation on the MultiWOZ 2.1 dataset demonstrates that our approach, when used alongside robust QA models, outperforms existing zero-shot methods in the challenging task of zero-shot cross domain adaptation-given a comparable amount of domain knowledge during data creation. Finally, we analyze the impact of the types of questions used, and demonstrate that the algorithmic approach outperforms template-based question generation.",
        img="zero-shot-dst.png", cap="Generating questions and answers from a dialogue to extract slot values without human annotation.",
        links=[("PDF", "https://dl.acm.org/doi/pdf/10.1145/3539618.3592010"), ("DOI", "https://doi.org/10.1145/3539618.3592010")],
    ),
    dict(
        slug="user-behavior", group="research", year=2026, edition=None,
        title="Large-Scale User Behavior Analysis in Multimodal AI-Assisted Manual Task Execution",
        authors="Rafael Ferreira, Diogo Tavares, Diogo Glória-Silva, David Semedo, João Magalhães",
        venue="EPIA 2026",
        gist="A study of thousands of in-the-wild users: interaction flows, intents, conversational traits and what drives satisfaction.",
        abstract="Conversational Task Assistants (CTAs) are multimodal dialogue systems that support users in complex real-world tasks such as cooking and DIY through voice, text, image, and video interactions. Prior user studies have focused on controlled settings, leaving limited understanding of real-world CTA usage at scale. In this work, we present a large-scale study of CTA usage based on thousands of users in-the-wild. Our large-scale real-world data analysis unveils new understandings of (i) user-CTA interaction flows, (ii) user intents, (iii) user conversational traits, and (iv) behavioral factors associated with user satisfaction. Our findings reveal key opportunities for future research in CTAs, particularly in user interaction design and task engagement, concluding with concrete design guidelines.",
        img="user-behavior.png", cap="An illustrative conversation showing the multi-stage nature of the interaction and its sub-flows.",
        links=[("DOI", "https://doi.org/10.1007/978-3-032-44472-1_19"), ("arXiv", "https://arxiv.org/abs/2609.07594")],
    ),
    dict(
        slug="wizard-of-curiosities", group="research", year=2023, edition=None,
        title="The Wizard of Curiosities: Enriching Dialogues with Fun Facts",
        authors="Frederico Vicente, Rafael Ferreira, David Semedo, João Magalhães",
        venue="SIGDIAL 2023",
        gist="Curated fun facts for cooking and DIY dialogues; an A/B test with over 1000 conversations shows a 9.7% relative rating improvement.",
        abstract="Introducing curiosities in a conversation is a way to teach something new to the person in a pleasant and enjoyable way. Enriching dialogues with contextualized curiosities can improve the users' perception of a dialog system and their overall user experience. In this paper, we introduce a set of curated curiosities, targeting dialogues in the cooking and DIY domains. In particular, we use real human-agent conversations collected in the context of the Amazon Alexa TaskBot challenge, a multimodal and multi-turn conversational setting. According to an A/B test with over 1000 conversations, curiosities not only increase user engagement, but provide an average relative rating improvement of 9.7%.",
        img="wizard-of-curiosities.png", cap="A curiosity enclosed by an opener and a closer.",
        links=[("DOI", "https://doi.org/10.18653/v1/2023.sigdial-1.13"), ("arXiv", "https://arxiv.org/abs/2309.11283"), ("Dataset", "https://github.com/Mr-Vicente/Curiosity-Dataset")],
    ),
    dict(
        slug="vigia", group="research", year=2026, edition=None,
        title="VIGiA: Instructional Video Guidance via Dialogue Reasoning and Retrieval",
        authors="Diogo Glória-Silva, David Semedo, João Magalhães",
        venue="Findings of EACL 2026",
        gist="A multimodal dialogue model that reasons over instructional video plans and retrieves plan steps as text or video; over 90% accuracy on plan-aware VQA.",
        abstract="We introduce VIGiA, a novel multimodal dialogue model designed to understand and reason over complex, multi-step instructional video action plans. Unlike prior work which focuses mainly on text-only guidance, or treats vision and language in isolation, VIGiA supports grounded, plan-aware dialogue that requires reasoning over visual inputs, instructional plans, and interleaved user interactions. To this end, VIGiA incorporates two key capabilities: (1) multimodal plan reasoning, enabling the model to align uni- and multimodal queries with the current task plan and respond accurately; and (2) plan-based retrieval, allowing it to retrieve relevant plan steps in either textual or visual representations. Experiments were done on a novel dataset with rich Instructional Video Dialogues aligned with Cooking and DIY plans. Our evaluation shows that VIGiA outperforms existing state-of-the-art models on all tasks in a conversational plan guidance setting, reaching over 90% accuracy on plan-aware VQA.",
        img="vigia.png", cap="VIGiA is grounded on multimodal instructional plans, with plan reasoning and plan-based retrieval.",
        links=[("DOI", "https://doi.org/10.18653/v1/2026.findings-eacl.208"), ("arXiv", "https://arxiv.org/abs/2602.19146"), ("Code", "https://github.com/dmgcsilva/vigia")],
    ),
    dict(
        slug="zero-shot-multimodal-agents", group="research", year=2022, edition=None,
        title="Zero-shot Generalization of Multimodal Dialogue Agents",
        authors="Diogo Tavares",
        venue="ACM Multimedia 2022",
        gist="Data-centric observations and research hypotheses on keeping production-ready multimodal assistants accurate, focused and robust.",
        abstract="Multimodal conversational agents are an ever expanding field which benefits from the introduction of large language models. Production-ready robust conversational assistants trade breadth of scope for higher accuracy and general dialogue quality. These conversational assistants must be able to maintain the conversation focused, respond appropriately to user requests, maintain a certain level of natural response generation, be robust to out-of-scope and chitchat attempts, and, of course, be accurate in assisting the user in reaching their domain-specific goals. This work discusses data-centric observations, alongside providing research hypothesis for future, and some of my already developed work, to be expanded throughout my PhD.",
        img="zero-shot-multimodal-agents.png", cap="Example of a multimodal shopping dialogue where the agent must stay focused and handle an out-of-scope request.",
        links=[("DOI", "https://doi.org/10.1145/3503161.3548759")],
    ),
    dict(
        slug="nl2vi", group="research", year=2023, edition=None,
        title="Transferring Visual Attributes from Natural Language to Verified Image Generation",
        authors="Rodrigo Valério, João Bordalo, Michal Yarom, Yonatan Bitton, Idan Szpektor, João Magalhães",
        venue="arXiv preprint, 2023",
        gist="NL2VI turns a natural prompt into a visual prompt, generates an image and verifies it with VQA, improving consistency by up to 11%.",
        abstract="Text to image generation methods (T2I) are widely popular in generating art and other creative artifacts. While visual hallucinations can be a positive factor in scenarios where creativity is appreciated, such artifacts are poorly suited for cases where the generated image needs to be grounded in complex natural language without explicit visual elements. In this paper, we propose to strengthen the consistency property of T2I methods in the presence of natural complex language, which often breaks the limits of T2I methods by including non-visual information, and textual elements that require knowledge for accurate generation. To address these phenomena, we propose a Natural Language to Verified Image generation approach (NL2VI) that converts a natural prompt into a visual prompt, which is more suitable for image generation. A T2I model then generates an image for the visual prompt, which is then verified with VQA algorithms. Experimentally, aligning natural prompts with image generation can improve the consistency of the generated images by up to 11% over the state of the art. Moreover, improvements can generalize to challenging domains like cooking and DIY tasks, where the correctness of the generated image is crucial to illustrate actions.",
        img="nl2vi.png", cap="The NL2VI method: an LLM generates the visual prompt and the verification questions, which a VQA model answers about the generated image.",
        links=[("arXiv", "https://arxiv.org/abs/2305.15026")],
    ),
    dict(
        slug="coherent-sequences", group="research", year=2024, edition=None,
        title="Generating Coherent Sequences of Visual Illustrations for Real-World Manual Tasks",
        authors="João Bordalo, Vasco Ramos, Rodrigo Valério, Diogo Glória-Silva, Yonatan Bitton, Michal Yarom, Idan Szpektor, João Magalhães",
        venue="ACL 2024",
        gist="Consistent image sequences for recipes and DIY guides, combining a latent diffusion model with an LLM and a copy mechanism.",
        abstract="Multistep instructions, such as recipes and how-to guides, greatly benefit from visual aids, such as a series of images that accompany the instruction steps. While Large Language Models (LLMs) have become adept at generating coherent textual steps, Large Vision/Language Models (LVLMs) are less capable of generating accompanying image sequences. The most challenging aspect is that each generated image needs to adhere to the relevant textual step instruction, as well as be visually consistent with earlier images in the sequence. To address this problem, we propose an approach for generating consistent image sequences, which integrates a Latent Diffusion Model (LDM) with an LLM to transform the sequence into a caption to maintain the semantic coherence of the sequence. In addition, to maintain the visual coherence of the image sequence, we introduce a copy mechanism to initialise reverse diffusion processes with a latent vector iteration from a previously generated image from a relevant step. Both strategies will condition the reverse diffusion process on the sequence of instruction steps and tie the contents of the current image to previous instruction steps and corresponding images. Experiments show that the proposed approach is preferred by humans in 46.6% of the cases against 26.6% for the second best method. In addition, automatic metrics showed that the proposed method maintains semantic coherence and visual consistency across steps in both domains.",
        img="coherent-sequences.jpg", cap="Recipe illustrations produced by different methods for maintaining visual coherence; the last column is the proposed method.",
        links=[("DOI", "https://doi.org/10.18653/v1/2024.acl-long.690"), ("arXiv", "https://arxiv.org/abs/2405.10122"), ("Code", "https://github.com/novasearch/generating-coherent-sequences")],
    ),
]
PUBS.sort(key=lambda p: -p["year"])

TOPICS = {
    "twiz-v2": ["system"], "twiz-v1": ["system"], "twiz": ["system"],
    "plan-llm": ["dialogue"], "zero-shot-dst": ["dialogue"], "zero-shot-multimodal-agents": ["dialogue"],
    "wizard-of-curiosities": ["dialogue", "users"], "task-segmentation": ["dialogue"],
    "vigia": ["dialogue", "vision"], "show-and-guide": ["dialogue", "vision"], "nl2vi": ["vision"], "coherent-sequences": ["vision"],
    "rating-prediction": ["users"], "user-simulation": ["users"], "user-behavior": ["users"],
}
TOPIC_LABELS = [("all", "All"), ("system", "TWIZ systems"), ("dialogue", "Dialogue"),
                ("vision", "Vision & video"), ("users", "Users & evaluation")]
GROUPS = [("system", "TWIZ system papers"), ("research", "Research papers from the TWIZ project")]

# --------------------------------------------------------------------------
# Layout
# --------------------------------------------------------------------------
ICONS = {
    "chat": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H9l-5 4v-4H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/><path d="M8 10h8M8 13h5"/></svg>',
    "media": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M10 8.5v5l4.5-2.5z"/><path d="M7 21h10"/></svg>',
    "shuffle": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7h3.5c2.5 0 3.7 1.3 5 3.5l1 1.7c1.3 2.2 2.5 3.5 5 3.5H21"/><path d="M18 12.5l3 3.2-3 3.3"/><path d="M3 17h3.5c1.6 0 2.6-.6 3.5-1.6"/><path d="M13.5 8.4c.9-.9 1.8-1.4 3.5-1.4H21"/><path d="M18 3.8L21 7l-3 3.3"/></svg>',
}


def icon(name):
    return f'<span class="ico">{ICONS[name]}</span>'


NAV = [("index.html", "Home"), ("project.html", "The Project"), ("editions.html", "Editions"),
       ("publications.html", "Publications")]


def page(path, title, body, desc="", depth=0, active=""):
    up = "../" * depth
    og_img = (SITE_URL.rstrip("/") + "/assets/img/social.png") if SITE_URL else f"{up}assets/img/social.png"
    nav = "".join(
        f'<a href="{up}{h}"{" class=on" if h == active else ""}>{t}</a>' for h, t in NAV)
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc or DEFAULT_DESC)}">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{up}assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="TWIZ">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc or DEFAULT_DESC)}">
<meta property="og:image" content="{og_img}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{up}style.css"></head><body>
<header class="top"><div class="bar"><a class="brand" href="{up}index.html">TWIZ</a><nav>{nav}</nav></div></header>
{body}
<footer><div class="flogos"><a class="flogo" href="https://www.fct.unl.pt/"><img src="{up}assets/img/nova-fct-logo.png" alt="NOVA FCT"></a><a class="flogo lincs" href="https://nova-lincs.di.fct.unl.pt/"><img src="{up}assets/img/nova-lincs-logo.svg" alt="NOVA LINCS"></a></div>TWIZ · NOVA University Lisbon · Alexa Prize TaskBot Challenge
<p class="contact">Contact: rah.ferreira [at] campus.fct.unl.pt</p></footer>
</body></html>"""
    # external links open in a new tab
    doc = re.sub(r'<a ([^>]*?)href="(https?://[^"]+)"([^>]*)>',
                 lambda m: f'<a {m.group(1)}href="{m.group(2)}"{m.group(3)} target="_blank" rel="noopener">', doc)
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")


def teaser(p, up):
    """Path to a teaser image (cropped figure or generated placeholder)."""
    return f"{up}assets/img/{p['img']}" if p["img"] else f"{up}assets/img/teaser-{p['slug']}.svg"


def write_placeholder(p):
    a, b = p["tint"]
    words, lines, cur = p["title"].split(), [], ""
    for w in words:
        if len(cur) + len(w) > 26:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    text = "".join(f'<tspan x="40" dy="{0 if i == 0 else 34}">{E(l)}</tspan>' for i, l in enumerate(lines[:4]))
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>
<rect width="640" height="360" fill="url(#g)"/>
<text x="560" y="90" font-size="64" text-anchor="middle">{p['icon']}</text>
<text x="40" y="170" font-family="system-ui,sans-serif" font-size="28" font-weight="700" fill="#fff">{text}</text>
<text x="40" y="330" font-family="system-ui,sans-serif" font-size="18" fill="#ffffffcc">{E(p['venue'].split(',')[0])}</text></svg>"""
    (ROOT / f"assets/img/teaser-{p['slug']}.svg").write_text(svg, encoding="utf-8")


def card(p, up=""):
    tag = f'<span class="chip">{p["edition"]}</span>' if p["edition"] else ""
    href = f"{up}publications/{p['slug']}.html"
    links = "".join(f'<a class="btn ghost sm" href="{u}">{E(t)}</a>' for t, u in p["links"])
    return f"""<article class="pub" data-topics="{" ".join(TOPICS[p["slug"]])}">
<h3><a href="{href}">{E(p['title'])}</a></h3>
<p class="au">{E(p['authors'])}</p>
<div class="meta">{E(p['venue'])} {tag}</div>
<a class="th" href="{href}"><img src="{teaser(p, up)}" alt="Teaser for {E(p['title'])}" loading="lazy"></a>
<p class="gist">{E(p['gist'])}</p>
<p class="links">{links}<a class="abs" href="{href}">Abstract →</a></p></article>"""


def build():
    (ROOT / "assets/img").mkdir(parents=True, exist_ok=True)
    for p in PUBS:
        if not p["img"]:
            write_placeholder(p)

    # ---- Home
    page("index.html", "TWIZ – Task Wizard", f"""
<section class="hero"><div class="wrap">
<div>
<p class="kicker">NOVA University Lisbon · Alexa Prize TaskBot Challenge</p>
<h1>TWIZ</h1><p class="lead">TWIZ, the Task Wizard, is a conversational assistant that guides people step by step through complex manual tasks, like cooking and DIY, using voice, images and video.</p>
<p class="results"><span class="badge">★ Winner · TaskBot Challenge 2</span></p>
</div></div>
</section>
<main class="wrap">
<section class="demo">
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/_2AGoPbyVFA" title="TWIZ demo video" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>
</section>
<section><h2>Three research questions</h2><div class="grid3">
<div class="card">{icon("chat")}<h3>Humanly-shaped conversations</h3><p>Deliver task information in a knowledgeable, natural way, not as a list of steps read aloud.</p></div>
<div class="card">{icon("media")}<h3>Multimodal stimulus</h3><p>Combine voice, images and video so each step is easier to follow and more engaging.</p></div>
<div class="card">{icon("shuffle")}<h3>Zero-shot conversational flows</h3><p>Stay robust in situations the system has not seen before.</p></div></div>
<p><a class="btn" href="project.html">Learn about the project →</a></p></section>
<section><h2>Two editions</h2><div class="grid2">
<a class="card link" href="editions.html#twiz"><span class="tag">TaskBot Challenge 2021</span><h3>TWIZ</h3><p>The first TWIZ guided users through recipes and DIY tasks with robust dialogue, step-by-step multimodal guidance and fun facts that kept conversations engaging without overloading the user.</p><p class="go">Explore the first edition →</p></a>
<a class="card link" href="editions.html#twiz-v2"><span class="tag">TaskBot Challenge 2022</span><h3>TWIZ-v2 <span class="badge sm">★ Winner</span></h3><p>TWIZ-v2 added creative cooking from the ingredients in your fridge, voice-driven navigation inside videos, generated illustrations and TWIZ-LLM, a language model for talking about manual tasks.</p><p class="go">Explore the second edition →</p></a></div></section>
<section><p><a class="btn" href="publications.html">Browse all publications →</a></p></section></main>""", active="index.html")

    # ---- Project
    page("project.html", "The TWIZ project", f"""
<main class="wrap narrow"><h1>The Project</h1>
<p class="lead">TWIZ (Task Wizard) is a conversational task assistant that helps users complete real-world tasks step by step.</p>
<p>It runs on Alexa devices both with and without a screen, combining spoken guidance with images and video. TWIZ was developed by a research team at NOVA University Lisbon for the Amazon Alexa Prize TaskBot Challenge, and was deployed to real Alexa users whose ratings and feedback drove its development.</p>
<figure><img src="assets/img/user-behavior.png" alt="A user following a recipe with TWIZ on an Alexa device with a screen, from search to rating"><figcaption>A conversation with TWIZ on an Alexa device with a screen: search, task navigation, questions, video interaction and a final rating.</figcaption></figure>
<h2>The Alexa Prize TaskBot Challenge</h2>
<p>The <a href="https://www.amazon.science/alexa-prize/taskbot-challenge/2022">Alexa Prize TaskBot Challenge</a> is a competition run by Amazon in which university teams build conversational assistants that help people through complex tasks, such as cooking and other at-home activities, as their needs change along the way. Doing this well takes a combination of AI techniques, including knowledge representation, commonsense reasoning, and language understanding and generation.</p>
<p>The assistants are tested by real customers. People with an Alexa device are connected at random to one of the participating university teams' assistants, and after the conversation they give a verbal rating and optional feedback. That feedback goes back to the teams to help them improve.</p>
<p>The TaskBot Challenge was the first conversational AI challenge to include multimodal experiences: on devices with a screen, such as the Echo Show or Fire TV, customers get step-by-step instructions, images and videos together with the spoken guidance.</p>
<p>NOVA School of Science and Technology took part in both editions with TWIZ. The team finished second in the first challenge and won the second.</p>
<h2>The aims of TWIZ</h2>
<p>TWIZ is built around three research questions:</p>
<div class="card">{icon("chat")}<h3>1 · Humanly-shaped conversations</h3><p>Provide information in a knowledgeable way, adapting task content to a spoken, turn-by-turn conversation. Related papers: <a href="publications/task-segmentation.html">conversational task segmentation</a> and <a href="publications/plan-llm.html">plan-grounded LLMs</a>.</p></div>
<div class="card">{icon("media")}<h3>2 · Multimodal stimulus</h3><p>Use voice, images and video together: task illustrations, step screens, and navigating inside videos with voice commands. Related papers: <a href="publications/show-and-guide.html">Show and Guide</a>, <a href="publications/vigia.html">VIGiA</a>, <a href="publications/nl2vi.html">verified image generation (NL2VI)</a> and <a href="publications/coherent-sequences.html">coherent sequences of visual illustrations</a>.</p></div>
<div class="card">{icon("shuffle")}<h3>3 · Zero-shot conversational flows</h3><p>Make the interaction robust to unseen scenarios and user detours, using LLMs and prompting strategies. Related papers: <a href="publications/zero-shot-dst.html">zero-shot dialogue state tracking</a> and <a href="publications/user-simulation.html">user simulation</a>.</p></div>
<p><a class="btn" href="editions.html">See the two editions →</a></p></main>""", active="project.html")

    # ---- Editions
    page("editions.html", "TWIZ editions", f"""
<main class="wrap narrow"><h1>The two editions</h1>
<div class="editions">
<section class="ed" id="twiz"><div class="ed-head"><span class="tag">First edition · TaskBot Challenge 2021</span><h2>TWIZ</h2></div>
<div class="ed-body">
<p>The first TWIZ guided users through recipes and DIY tasks, drawing on DIY task guides and recipe sources. The goal was to spread the user's cognitive load across the stages of a task while keeping the interaction fun, through four principles:</p>
<ul><li><strong>Robust dialogue</strong> built for real, in-the-wild conversations, with intent detection that combines phoneme-based matching, rules and a BERT-based model.</li>
<li><strong>Effective task grounding</strong> to help users find the right task quickly.</li>
<li><strong>Immersive multimodal guidance</strong> with images, step videos and 3D recipe previews.</li>
<li><strong>Engagement and curiosity</strong> through task-specific fun facts.</li></ul>
<figure><a href="assets/img/twiz-v1-architecture.png" target="_blank" rel="noopener"><img src="assets/img/twiz-v1-architecture.png" alt="TWIZ first edition architecture"></a><figcaption>Components of the first TWIZ system.</figcaption></figure>
</div></section>
<section class="ed" id="twiz-v2"><div class="ed-head"><span class="tag">Second edition · TaskBot Challenge 2022</span><h2>TWIZ-v2</h2><span class="badge">★ Winner</span></div>
<div class="ed-body">
<p>TWIZ-v2 expands on the first TWIZ and is organised around three research questions: humanly-shaped conversations, multimodal stimulus and zero-shot conversational flows. A dialogue manager based on an event-driven state machine guides the user through grounding, task overview, task execution and completion.</p>
<p>New in the second edition:</p>
<ul><li><strong>Creative cooking:</strong> compose a recipe from the ingredients in your fridge, with generated illustrations. <a href="https://www.youtube.com/playlist?list=PLC5saXed4eNtMDJPITQ0M4i0SGD83k_gy">Watch the demos</a>.</li>
<li><strong>Video navigation by voice:</strong> ask "when did the chef mix in the flour?" and jump to that moment. <a href="https://www.youtube.com/playlist?list=PLC5saXed4eNsebM8C4W5S_BQ9ADEgwH57">Watch the demos</a>.</li>
<li><strong>Zero-shot intent detection:</strong> recognising intents the system has never seen.</li>
<li><strong>TWIZ-LLM:</strong> a large language model trained to dialogue about complex manual tasks.</li>
<li><strong>Generative task illustration:</strong> text-to-image illustrations for tasks that lack good pictures.</li></ul>
<figure><a href="assets/img/twiz-v2-screens.png" target="_blank" rel="noopener"><img src="assets/img/twiz-v2-screens.png" alt="TWIZ-v2 screens"></a><figcaption>TWIZ screens: welcome, search results, "What's in my fridge?", ingredients, task step and video dialogue.</figcaption></figure>
<p>Ratings and feedback from real users showed TWIZ-v2 to be an effective and robust assistant, able to guide people through tasks while providing several multimodal stimuli.</p>
</div></section>
</div>
<p><a class="btn" href="publications.html">Browse all publications →</a></p></main>""", active="editions.html")

    # ---- Publications index
    sections = ""
    for g, label in GROUPS:
        items = "".join(card(p) for p in PUBS if p["group"] == g)
        sections += f'<section class="group"><h2>{label}</h2><div class="pubs">{items}</div></section>'
    filters = "".join(f'<button type="button" data-topic="{k}"{" class=on" if k == "all" else ""}>{v}</button>' for k, v in TOPIC_LABELS)
    page("publications.html", "TWIZ publications", f"""
<main class="wrap"><h1>Publications</h1>
<p class="lead">Papers describing the TWIZ systems and the research they enabled.</p>
<div class="filters" role="group" aria-label="Filter by topic">{filters}</div>{sections}</main>
<script>
document.querySelectorAll('.filters button').forEach(function(b){{b.addEventListener('click',function(){{
  var t=b.dataset.topic;
  document.querySelectorAll('.filters button').forEach(function(x){{x.classList.toggle('on',x===b)}});
  document.querySelectorAll('.pub').forEach(function(a){{a.hidden=!(t==='all'||a.dataset.topics.split(' ').indexOf(t)>-1)}});
  document.querySelectorAll('section.group').forEach(function(g){{g.hidden=!g.querySelector('.pub:not([hidden])')}});
}})}});
</script>""",
         active="publications.html")

    # ---- Publication pages
    for p in PUBS:
        links = "".join(f'<a class="btn ghost" href="{u}">{E(t)}</a> ' for t, u in p["links"])
        cap = f"<figcaption>{E(p['cap'])}</figcaption>" if p.get("cap") else \
            ""
        page(f"publications/{p['slug']}.html", p["title"], f"""
<main class="wrap narrow"><p><a href="../publications.html">← All publications</a></p>
<div class="meta">{E(p['venue'])}</div><h1>{E(p['title'])}</h1><p class="au">{E(p['authors'])}</p>
<figure><img src="{teaser(p, '../')}" alt="Teaser figure for {E(p['title'])}">{cap}</figure>
<h2>Abstract</h2><p>{E(p['abstract'])}</p><p class="links">{links}</p></main>""",
             desc=p["gist"], depth=1, active="publications.html")


if __name__ == "__main__":
    build()
    print("built", len(PUBS), "publication pages")
