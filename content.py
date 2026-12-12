"""All portfolio content lives here, so updating the site means editing data, not HTML.

Templates read these structures; adding a publication, project or certificate is
one new dict in the right list.
"""

PROFILE = {
    "name": "Sangam Parajuli",
    "role": "Computer Engineer",
    "credential": "Nepal Engineering Council Licensed Computer Engineer",
    "location": "Kathmandu, Nepal",
    "email": "sangamparajuli99@gmail.com",
    "bio": [
        (
            "I graduated in Computer Engineering from Thapathali Campus, Tribhuvan University, in 2026 and now work "
            "there as a teaching assistant."
        ),
        (
            "My research covers speech recognition for low-resource languages (a 129M-parameter Nepali model that "
            "runs on a CPU), tokenization for Nepali language models, and computer architecture (hiding DRAM refresh "
            "stalls). I am also interested in large language models and reasoning models. Before teaching, I was an "
            "AI research intern on the speech team at Wiseyak."
        ),
    ],
    # Short version, shown when the site is shared as a link.
    "summary": (
        "I build speech and language systems that run efficiently on everyday hardware. "
        "My work spans automatic speech recognition for low-resource languages, model "
        "compression for deployment, and computer architecture research."
    ),
    "interests": [
        "Speech Recognition (ASR)",
        "Low-Resource NLP",
        "Large Language Models (LLMs)",
        "Reasoning Models",
        "Efficient ML & Quantization",
    ],
    "cv": "Sangam_Parajuli_Academic_CV.pdf",
    "photo": "images/profile_new.jpg",
    "photo_caption": "Me at 5000M",
    "last_updated": "December 2026",
    "links": {
        "github": {"label": "GitHub", "handle": "@Sangameeee", "url": "https://github.com/Sangameeee"},
        "linkedin": {"label": "LinkedIn", "handle": "/in/sangamparajuli", "url": "https://www.linkedin.com/in/sangamparajuli"},
        "huggingface": {"label": "Hugging Face", "handle": "gam30", "url": "https://huggingface.co/gam30"},
        "researchgate": {"label": "ResearchGate", "handle": "Sangam Parajuli", "url": "https://www.researchgate.net/profile/Sangam-Parajuli-2"},
        "orcid": {"label": "ORCID", "handle": "0009-0009-5429-5522", "url": "https://orcid.org/0009-0009-5429-5522"},
    },
}

PUBLICATIONS = [
    {
        "key": "parajuli2026efficiency",
        "title": "Efficiency Over Scale: A Lightweight Approach to Nepali Automatic Speech Recognition",
        "authors": ["Sangam Parajuli", "Saurav Katwal", "Shaswot Poudyal", "Shreejay Shakya", "Bibek Gyawali"],
        "venue": "International Journal on Engineering Technology",
        "volume": 4,
        "number": 1,
        "bibtype": "article",
        "year": None,  # add once the issue is out
        "area": "Speech Recognition",
        "status": "In press",
        "doi": "10.13140/RG.2.2.33145.63849",
        "doi_label": "Preprint DOI",
        "abstract": (
            "Nepali ASR has mostly relied on oversized multilingual models that struggle on everyday "
            "hardware. We fine-tune a compact 129M-parameter IndicConformer hybrid CTC/RNNT model for "
            "Nepali. It reaches 31.40% WER on clean FLEURS Nepali, ahead of Whisper Small (69.5%) and "
            "Whisper Medium (54.4%), and holds 33.75% WER under noise. Dynamic INT8 quantization brings "
            "the deployable model to 133.9 MB, so transcription runs fast on a CPU without a GPU."
        ),
        "links": [
            {"label": "Paper", "url": "https://www.researchgate.net/publication/417625098_Efficiency_Over_Scale_A_Lightweight_Approach_to_Nepali_Automatic_Speech_Recognition"},
            {"label": "Model", "url": "https://huggingface.co/gam30/nepali-automatic-speech-recognition"},
            {"label": "Dataset", "url": "https://huggingface.co/datasets/gam30/Nepali-asr-train-val"},
            {"label": "Noisy benchmark", "url": "https://huggingface.co/datasets/gam30/nepali-asr-test-set-all-noisy"},
        ],
    },
    {
        "key": "katwal2026racing",
        "title": "Racing Versus Routing for Hiding DRAM Refresh Stalls with Cross-Channel Replicas",
        "authors": ["Saurav Katwal", "Sangam Parajuli", "Sudin Shrestha", "Bibek Gyawali"],
        "venue": "Preprint, SSRN",
        "year": 2026,
        "area": "Computer Architecture",
        "doi": "10.2139/ssrn.7537683",
        "abstract": (
            "Periodic DRAM refreshes block reads and amplify tail latency, up to 34× at the 99th "
            "percentile. We compare racing and routing strategies that use cross-channel replicas to "
            "hide refresh stalls, evaluated in gem5 and Ramulator 2, and propose an adaptive decision "
            "procedure based on memory-traffic trade-offs."
        ),
        "links": [
            {"label": "Paper", "url": "https://doi.org/10.2139/ssrn.7537683"},
        ],
    },
    {
        "key": "katwal2027marginal",
        "title": "Marginal-Utility Akshara Inventories for Nepali BPE under a Fixed Vocabulary Budget",
        "authors": ["Saurav Katwal", "Bibek Gyawali", "Nutan Gyawali", "Prawesh Poudel", "Sangam Parajuli"],
        "venue": "Proceedings of AICTC-2027 (Springer)",
        "bibtype": "inproceedings",
        "year": 2027,
        "area": "NLP · Tokenization",
        "status": "In press · Accepted for oral presentation",
        "doi": None,
        "abstract": (
            "Byte-level BPE often cuts Nepali syllables (aksharas) into meaningless byte pieces. We give a "
            "simple rule for how many whole aksharas to reserve in a fixed 32k vocabulary: keep one only "
            "if it saves more tokens than the merge it replaces. The resulting 1,930-akshara tokenizer "
            "keeps 99.91% of syllables whole (byte-level BPE: 97.40%) at the same tokens per word and "
            "trains faster. Across twelve 100M-parameter language models, its bits per byte on Nepali "
            "showed no significant difference from SentencePiece."
        ),
        "links": [],
    },
]

EXPERIENCE = [
    {
        "role": "Teaching Assistant, Multimedia System (CT 785 03)",
        "org": "Thapathali Campus, Institute of Engineering, Tribhuvan University",
        "period": "Dec 2026 – Present",
        "location": "Kathmandu, Nepal",
        "summary": (
            "Teach Multimedia System, an 8th-semester elective for undergraduates in Electronics, "
            "Communication and Information Engineering."
        ),
        "points": [
            "Lecture on the fundamentals of digital sound and speech, images, video and animation.",
            "Take students through data compression, from entropy coding and the discrete cosine transform (DCT) to the JPEG and MPEG standards.",
            "Make interactive, hands-on lab exercises and guide students as they run them in the lab sessions.",
        ],
        "tags": [],
    },
    {
        "role": "AI Research Intern, Speech Team",
        "org": "Wiseyak",
        "org_url": "https://wiseyak.com/",
        "period": "Dec 2025 – Mar 2026",
        "location": "Kathmandu, Nepal",
        "summary": (
            "Worked on multilingual end-to-end Automatic Speech Recognition (ASR) and Text-to-Speech (TTS) "
            "systems for English, Nepali, Hindi and Maithili."
        ),
        "points": [
            "Led data refinement pipelines that produced clean training corpora for multilingual ASR.",
            "Built domain classification for speech data across topics, improving model generalization and robustness.",
            "Improved ASR models through iterative experiments, error analysis and fine-tuning in all four languages.",
            "Worked with product teams to match speech system capabilities to real-world requirements.",
        ],
        "tags": ["ASR", "TTS", "Data pipelines", "Multilingual"],
        "document": {"label": "Internship certificate", "file": "images/intern_letter.pdf"},
    },
]

FEATURED_PROJECTS = [
    {
        "title": "Bilingual Speech-to-Speech Assistant (Nepali & English)",
        "summary": (
            "A modular conversational pipeline where ASR, language modelling, retrieval, translation and "
            "TTS are separate components that can be trained and swapped independently."
        ),
        "results": [
            {"value": "11.51%", "label": "CER, FLEURS (Nepali)"},
            {"value": "31.40%", "label": "WER, FLEURS (Nepali)"},
            {"value": "0.930", "label": "BERTScore-F1 with RAG"},
            {"value": "134 MB", "label": "quantized ASR, from 470 MB"},
        ],
        "points": [
            "Fine-tuned Conformer ASR for both languages; the Nepali model beats every Whisper variant with fewer parameters.",
            "Trained a decoder-only GPT-2-style language model with FAISS-backed retrieval over recent Nepali news to reduce hallucination (ROUGE-L 0.586).",
            "Exported to ONNX with INT8 dynamic quantization for a 71.5% size reduction at negligible accuracy cost.",
        ],
        "stack": ["PyTorch", "NVIDIA NeMo", "Conformer", "GPT-2", "RAG", "FAISS", "ONNX", "INT8"],
        "links": [
            {"label": "Code", "url": "https://github.com/Sangameeee/Nepali-audio-to-audio-pipeline"},
            {"label": "Model", "url": "https://huggingface.co/gam30/nepali-automatic-speech-recognition"},
            {"label": "Dataset", "url": "https://huggingface.co/datasets/gam30/Nepali-asr-train-val"},
            {"label": "Noisy benchmark", "url": "https://huggingface.co/datasets/gam30/nepali-asr-test-set-all-noisy"},
            {"label": "Report", "url": "https://www.researchgate.net/publication/405475700_Dual_Transformer_Pipeline_with_Conformer-Based_Speech_Recognition_for_nepali_language_and_Decoder-Only_Language_Modeling"},
        ],
        "images": [
            {"file": "images/audio_1.png", "alt": "Speech pipeline interface", "width": 1184, "height": 681},
            {"file": "images/audio_2.png", "alt": "Speech pipeline results", "width": 824, "height": 474},
        ],
    },
    {
        "title": "NoveltyAxis",
        "summary": "AI-powered research novelty assessment and verification platform.",
        "results": [],
        "points": [
            "Assesses hypothesis novelty, identifies prior art and uncovers research gaps by retrieving literature from arXiv, OpenAlex, Semantic Scholar and Crossref, citing verbatim paper excerpts.",
            "Automates manuscript review and verifies references by checking DOIs, author lists and retraction status.",
            "Ships as a single Rust binary with an embedded Next.js frontend, asynchronous agents and PostgreSQL, as hosted SaaS or a local CLI.",
        ],
        "stack": ["Rust", "Next.js", "PostgreSQL"],
        "links": [
            {"label": "Live", "url": "https://noveltyaxis.com/"},
        ],
        "images": [],
    },
    {
        "title": "Graphical Content Recognition with Editable Charts",
        "summary": (
            "Turns static PDFs and images into editable documents while keeping the original layout: "
            "text, tables, bar charts and pie charts are detected and rebuilt as editable elements."
        ),
        "results": [],
        "points": [
            "Built a custom labelled dataset for detecting text blocks, tables, bar graphs and pie charts.",
            "Trained a Detectron2 (R50-FPN-3x) layout detector and paired it with PaddleOCR for text.",
            "Reconstructs each element with dedicated computer-vision routines so charts stay editable.",
        ],
        "stack": ["Detectron2", "PaddleOCR", "OpenCV", "TensorFlow", "Python"],
        "links": [
            {"label": "Code", "url": "https://github.com/Sangameeee/Graphical-Content-Recognition-with-Editable-Charts-and-Layout-Retention"},
        ],
        "images": [
            {"file": "images/ML/1.png", "alt": "Layout detection example 1", "width": 1236, "height": 864},
            {"file": "images/ML/2.png", "alt": "Layout detection example 2", "width": 961, "height": 452},
            {"file": "images/ML/3.png", "alt": "Layout detection example 3", "width": 947, "height": 380},
            {"file": "images/ML/4.png", "alt": "Layout detection example 4", "width": 491, "height": 722},
        ],
    },
]

OTHER_PROJECTS = [
    {
        "title": "CMMS",
        "kind": "Desktop app",
        "summary": "Class Marking and Management System: a spreadsheet-style app for entering, calculating and saving marks as CSV.",
        "stack": ["C++", "Qt"],
        "links": [
            {"label": "Code", "url": "https://github.com/Sangameeee/cmmsMini"},
        ],
    },
]

EDUCATION = [
    {
        "degree": "Bachelor of Engineering in Computer Engineering",
        "school": "Institute of Engineering (IOE), Thapathali Campus, Tribhuvan University",
        "period": "2022 – 2026",
        "location": "Kathmandu, Nepal",
    },
]

CERTIFICATIONS = [
    {
        "title": "Introduction to TensorFlow for AI, Machine Learning, and Deep Learning",
        "issuer": "DeepLearning.AI · Coursera",
        "url": "https://www.coursera.org/account/accomplishments/verify/9NBL56CCBD5K",
    },
    {
        "title": "Supervised Machine Learning: Regression and Classification",
        "issuer": "Stanford & DeepLearning.AI · Coursera",
        "url": "https://www.coursera.org/account/accomplishments/verify/RNHGM87R9VV2",
    },
    {
        "title": "Data Analysis with Python",
        "issuer": "IBM · Coursera",
        "url": "https://www.coursera.org/account/accomplishments/verify/MG10DRKWLGTN",
    },
]

SKILLS = [
    {"group": "Machine Learning", "items": ["PyTorch", "TensorFlow", "NVIDIA NeMo", "scikit-learn", "Detectron2", "OpenCV", "PaddleOCR"]},
    {"group": "Speech & NLP", "items": ["Conformer / CTC / RNNT", "Transformers", "RAG", "FAISS", "WER/CER evaluation"]},
    {"group": "Deployment", "items": ["ONNX", "INT8 quantization", "Linux", "Git", "REST APIs"]},
    {"group": "Languages", "items": ["Python", "C", "C++", "C#", "JavaScript", "SQL"]},
    {"group": "Research tools", "items": ["gem5", "Ramulator 2", "NumPy", "pandas", "Matplotlib"]},
    {"group": "Web & apps", "items": ["Flask", "Django", "Tailwind CSS", "Qt", "Unity"]},
]
