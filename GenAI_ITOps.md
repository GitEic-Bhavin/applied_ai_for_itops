Generative AI for ITOps
---

Generative AI is subset of machine lerning that deals with generative data like Text, Images, Video, Audio etc.

Key Benefits

- It can understand human languages.

- GenAI model can also develop deep knowledge of specific domains like health care, finance etc.

- Generate human-like-text

- Create multiple unique outputs for same inputs.

What is LLM ?
---

Large Language Model form the foundations for generative ai in the natural language processing world.

LLMs are Neural network models that are built using Transformer Architectures.

LLMs can understands inputs in natural langauage and generate outputs in natural language. 

LLMs can answers based on its knowleges.

- Popular Models: 

  - 1. OpenAI: ChatGPT 3.5
  - 2. Google: PaLM 2
  - 3. Anthropic: Claude
  - 4. Meta: LLaMa



LLM GenAI Use Case 1: Log Data Extractions
---

![alt text](llm1.png)

- We have requirement of Use AI to Extract, Transform, Load ETL Ops for Log data extractions to solve problems.

- It means, we will requires to Integrate AI in your code env to see, interact your code ,applications, and extract logs to see , read logs and solves the issues.

- for that we will requires `Log Files`, `Log Format Definitions`, `Log Data Extractor`.

**Explainations**

- We have Log files.

- We created Log format definitions - Which tells how our logs has defined structures.

- 1st filed has timestamps, 2nd filed has username like root, ubuntu etc

- **Log data extractor** - This is script which will use our `Log formate definitions` to understand how our log files structure and what things, which content it should extracts.

- **Extracted Info** - After extractions ops dones, it will save this refined data, processed / analysis data to show as dashboards to identify what is wrongs.

- **LLM** - This refined, extracted data will send to the LLMs to review it. Once reviewd by LLMs it will gives a OutPut to users.

LLM GenAI Use Case 2: Incident Summarizations
---


Automatically generating an incident report using AI from logs, alerts, tickets, and chats

Instead of engineers manually writing reports, AI does it in seconds.


![alt text](llm2.png)

**Source Data**

  1. **Logs (Kibana/ELK)**
  2. **Incident Ticket(Jira)**
  3. **Chat Messages**
  4. **Symmary Template (RCA Template)** - We can Define here for our RCA Formate


**Step 1: Collect Data**

- Collect data from all data source like EKS Logs, Incident Ticket of that incident, chat history, Alerts, Metrics etc.

**Step 2: Summary Report Creator**

- This will collect all data from data sources and clean logs, and use Summary Template to define RCA Format for Incident Summary.

**Step 3: Prompt Creations**

- This will send this formated data to LLM to get better output to create RCA with defined format.

- But before sending this formated docs, data it will Generate prompt which will used by AI and LLMs.

```bash
"Analyze logs + ticket + chat. Generate Incident Summary with Timelines, RCA and Resolutions."
```

**Step 4: LLM Processing**

- Ai will now Understand sequence of events

- Can Identify Root Cause

- Can Extract Actions and create RCA for this Incident Summary.


