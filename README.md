# 🏥 Smart ICD-10 Medical Coding Engine

A cloud-deployed, AI-driven assistant designed to automatically map unstructured patient clinical scenarios, electronic health records (EHR) narratives, and multi-symptom profiles to official **ICD-10 Diagnostic Classification Codes**. 

This project bridges the gap between machine learning frameworks and health informatics workflows, showcasing how advanced **Natural Language Processing (NLP)** can streamline administrative clinical tasks, minimize human coding errors, and optimize medical billing accuracy.

---

## 🚀 Live Application Portal
You can interact with the live, cloud-hosted version of this medical AI engine here:
👉 **[https://universal-icd10-juaerynavzx63gtcqmyk3a.streamlit.app/]**

---

## 📱 About the Application

The **Smart ICD-10 Medical Coding Engine** is a specialized clinical tool designed to replicate the workflow of an expert medical coder. Brittle, legacy lookup tools rely on matching exact keywords—meaning if a physician types "high blood sugar" instead of "hyperglycemia," older apps fail to find a match. 

This app utilizes semantic artificial intelligence to understand the **clinical meaning** behind medical terminology. A user (such as a doctor, nurse, or hospital administrator) simply pastes a raw paragraph summarizing a patient's case, and the application instantly outputs the top 5 most appropriate international billing classifications alongside progress bars indicating the match confidence percentage.

> ⚠️ **Clinical Scope Note (Primary Diagnosis Focus):** This application is strictly designed to isolate and identify the **Primary Diagnosis Code** (the principal condition established after study to be chiefly responsible for occasioning the evaluation or admission of the patient). It functions as a primary classification qualifier and does not dynamically string together secondary comorbidity codes or procedural modifiers from a single narrative.

---

## 📊 Scanning Capabilities & Clinical Coverage

This application is equipped with a high-fidelity reference matrix explicitly covering **48 major universal primary disease streams** across **6 core physiological and psychological frameworks** commonly encountered in clinical pharmacy and hospital settings:

| Clinical Specialty Track | Diagnostic Categories Covered | Example Conditions Tracked |
| :--- | :--- | :--- |
| **Neurology & CNS** | 9 Major Disease Streams | Alzheimer's, Huntington's, Parkinson's, Epilepsy, Multiple Sclerosis, Unilateral Migraines, Bell's Palsy, Muscular Dystrophy, Chronic Insomnia. |
| **Endocrine & Metabolism** | 9 Major Disease Streams | Type 2 Diabetes, Diabetic Hyperglycemia, Acute Hypoglycemia, Hypothyroidism, Hyperthyroidism (Thyrotoxicosis), Hyperlipidemia, Obesity, Metabolic Dehydration, Hypopituitarism. |
| **Cardiovascular System** | 8 Major Disease Streams | Essential Hypertension, Acute Myocardial Infarction (Heart Attack), Coronary Artery Disease (CAD), Congestive Heart Failure (CHF), Atrial Fibrillation, Ischemic Stroke (CVA), Hypotension, Peripheral Vascular Disease (PVD). |
| **Respiratory Pathology** | 6 Major Disease Streams | Asthma, Chronic Obstructive Pulmonary Disease (COPD), Acute Bronchitis, Bacterial/Viral Pneumonia, Upper Respiratory Infections (Common Cold), Allergic Rhinitis. |
| **Infectious Disease** | 6 Major Disease Streams | Systemic Sepsis (Septicemia), Infectious Gastroenteritis (Stomach Flu), Herpes Simplex Virus (HSV), Lyme Disease, Human Immunodeficiency Virus (HIV), Respiratory Tuberculosis. |
| **Musculoskeletal & Mental** | 10 Major Disease Streams | Knee Osteoarthritis, Low Back Pain, Age-Related Osteoporosis, Fibromyalgia, Generalized Anxiety Disorder (GAD), Major Depressive Disorder (MDD), ADHD, PTSD, Bipolar Disorder, Anorexia Nervosa. |

The application scans text narratives for deep clinical markers (such as laboratory values, symptom frequencies, and anatomical radiating pain descriptions) to cross-map selections against these foundational categories.

---

## 🛠️ System Architecture & Workflow Explained

Here is the sequential technical breakdown of every phase we built and why:

### 1. The Core Infrastructure (Google Colab Environment)
* **What We Did:** Built and structured the data pipeline using cloud-allocated Jupyter Notebook runtimes.
* **Why We Did It:** Using cloud sandboxing eliminated local computer operating system conflicts, permitting an isolated, reproducible development pipeline pre-configured with active Python packages.

### 2. Comprehensive Clinical Dictionary Setup (`icd10codes.csv`)
* **What We Did:** Compiled a high-fidelity reference index spanning vital organ systems studied in clinical pharmacy.
* **Why We Did It:** Machine learning systems require ground-truth documentation. By standardizing these disease markers locally, we created a high-integrity evaluation directory for our model to crawl against.

### 3. Deep Learning Text Translation via Vector Embeddings
* **What We Did:** Implemented the pre-trained biomedical-capable transformer network `all-MiniLM-L6-v2` via the `sentence-transformers` library.
* **Why We Did It:** Computers cannot parse raw English. The model transforms complex clinical strings into mathematical space arrays (Vectors). This captures context: for example, the system understands that "polyuria" and "elevated fasting glucose" belong near the coordinate for **Diabetes (E11.9)**, even if the word "diabetes" is never typed.

### 4. Mathematical Comparison Matrix (`cosine_similarity`)
* **What We Did:** Integrated scikit-learn's cosine similarity metric to handle real-time input evaluations.
* **Why We Did It:** When a new user case scenario is entered, the app calculates the physical geometric distance between the user's text vector and all encoded vectors in our database. The system then mathematically isolates the top 5 closest diagnostic matches.

### 5. Cloud App Assembly & Production Deployment (`app.py` & Streamlit Cloud)
* **What We Did:** Built an interactive GUI using Streamlit, managed the system dependencies via a structured `requirements.txt` environment manifest, and hosted it live on Streamlit Community Cloud.
* **Why We Did It:** Code locked in an isolated file editor holds no operational utility. This step turned our back-end machine learning engine into a consumer-grade, live responsive web portal accessible to hospital personnel globally.

---

## 📦 Repository Components

* `app.py`: Core user interface logic, semantic similarity computations, and inference execution engine.
* `requirements.txt`: System checklist specifying precise data science software versions required by the cloud server.
* `icd10codes.csv`: Structured digital reference matrix housing codes and detailed symptom profiles.

---

## 🔮 Scalability Profile & Future Directions

While this functional prototype utilizes a localized 48-branch diagnostic data matrix to respect free-tier hosting RAM boundaries, the core architecture is **100% scalable to map all 70,000+ official global ICD-10-CM codes**. 

For enterprise healthcare deployments, the local data table file can be seamlessly replaced with an external cloud-hosted **Vector Database API (such as Pinecone or Milvus)**. This architectural migration allows instant, millisecond-level lookups across hundreds of thousands of longitudinal medical charts without increasing the local memory overhead of the hosting environment.
