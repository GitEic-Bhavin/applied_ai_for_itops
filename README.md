# Applied AI for ITOps: Root Cause Analysis (RCA) using Machine Learning

## Overview

a/
In modern ITOps environments, engineers constantly deal with alerts such as high latency, increased error rates, or service failures. Traditionally, identifying the root cause (RCA) of these issues requires manual investigation using logs, dashboards, and metrics.

This project demonstrates how **Applied AI** can be used to automate Root Cause Analysis by learning patterns from historical incident data.

The goal is simple:

> Given system symptoms (CPU, memory, latency, errors), predict the most likely root cause (e.g., Database Issue, Network Issue, Application Crash).

---

## 1. Understanding the Problem

We are solving a **classification problem**.

* **Input (X)**: System symptoms (metrics, logs, signals)
* **Output (Y)**: Root cause category

Example:

| CPU  | Memory | Error Rate | Root Cause |
| ---- | ------ | ---------- | ---------- |
| High | High   | High       | DB Issue   |
| Low  | Medium | High       | App Crash  |

The model learns from such past incidents and predicts root causes for new ones.

---

## 2. Data Preprocessing (Preparing Data for ML)

Before feeding data into a machine learning model, it must be converted into a format the model understands.

### 2.1 Load Data using Pandas

We use Pandas to load the dataset from a CSV file:

* Easy to read and inspect data
* Helps verify structure and data types

### 2.2 Validate Data

We check:

* Column names
* Data types
* Sample records

This ensures data is loaded correctly.

---

### 2.3 Convert Text Labels to Numbers (Label Encoding)

Machine learning models do not understand text values like:

* "DB Issue"
* "Network Issue"

So we convert them into numeric labels:

| Root Cause    | Encoded Value |
| ------------- | ------------- |
| DB Issue      | 0             |
| Network Issue | 1             |
| App Crash     | 2             |

This process is called **Label Encoding**.

---

### 2.4 Convert DataFrame to NumPy Array

Libraries like Keras/TensorFlow require data in NumPy format.

So we convert:

* Pandas DataFrame → NumPy array

---

### 2.5 Split Input and Output

We separate:

* **X (Features)** → All symptom columns
* **Y (Target)** → Root cause column

Think of it as:

* X = What we observe
* Y = What actually happened

---

### 2.6 One-Hot Encoding (For Target Variable)

Instead of using numeric labels directly, we convert them into one-hot format:

| Label | One-Hot Representation |
| ----- | ---------------------- |
| 0     | [1, 0, 0]              |
| 1     | [0, 1, 0]              |
| 2     | [0, 0, 1]              |

Why?

* Helps neural networks better understand categorical outputs
* Avoids unintended ranking between categories

---

### 2.7 Validate Shapes

We print shapes of X and Y to confirm correctness:

* Number of samples
* Number of features
* Number of classes

---

## 3. Building the Classification Model (Keras)

Now that the data is ready, we build a neural network using Keras.

---

### 3.1 What is the Model Doing?

The model learns patterns like:

* High latency + high error rate → DB issue
a/
* High CPU + crash logs → App failure

It generalizes from past incidents to predict future ones.

---

### 3.2 Hyperparameters

a/
These are training settings:

* **Epochs = 20** → Model sees full data 20 times
a/
* **Batch Size = 100** → Trains on 100 samples at a time

Example:

* 1000 samples / 100 batch = 10 batches per epoch

---

### 3.3 Validation Split

a/
* 80% → Training data
* 20% → Validation data

Purpose:

* Check if model is learning or memorizing

---

### 3.4 Model Architecture (Neural Network)

We use a Sequential model with 3 layers:

#### Layer 1 (Dense + ReLU)

* Learns basic patterns
* Activation: ReLU

#### Layer 2 (Dense + ReLU)

* Learns deeper relationships between symptoms

#### Output Layer (Softmax)

* Produces probability for each root cause

Example Output:

* DB Issue → 0.7
* Network Issue → 0.2
* App Crash → 0.1

Final prediction = highest probability

---

### 3.5 Activation Functions

#### ReLU (Rectified Linear Unit)

* Keeps positive values
* Removes negative values
* Helps model learn efficiently

#### Softmax

* Converts outputs into probabilities
* Ensures sum = 1

---

### 3.6 Compile the Model

We define how the model learns:

* **Optimizer = Adam** → adjusts model weights
* **Loss = Categorical Crossentropy** → measures prediction error

---

a/
### 3.7 Train the Model

Using `fit()`:

Process:

1. Model predicts output
2. Compare with actual result
3. Calculate error
4. Adjust weights
5. Repeat

This cycle runs for multiple epochs.

---

### 3.8 Model Summary

Displays:

* Number of layers
* Number of neurons
* Total parameters

---

### 3.9 Accuracy

Example: 86%

Meaning:

* Out of 100 validation samples
* Model predicts ~86 correctly

---

## 4. End-to-End Flow

```
Raw Incident Data
        ↓
Preprocessing (cleaning + encoding)
        ↓
Feature (X) & Target (Y)
        ↓
a/
Neural Network Training
        ↓
Model learns patterns
        ↓
New Incident Input
        ↓
Predicted Root Cause
```

---

## 5. Real-World Mapping (ITOps)

### Without AI

* Alert triggered
* Engineer checks logs
* Engineer checks metrics
* Manual RCA

### With AI

* Alert triggered
* Model predicts root cause instantly
* Faster resolution

---

## 6. Key Concepts Summary

* Pandas → Data handling
* NumPy → ML input format
* Label Encoding → Text to numbers
* One-Hot Encoding → ML-friendly output
* Neural Network → Pattern learner
* ReLU → Activation for hidden layers
* Softmax → Output probabilities
a/
* Epoch → Full training cycle
* Batch Size → Data chunk size
* Loss Function → Error measurement


# Use Case 2: Applied AI for ITOps - Helpdesk Automations

---

## 📌 Overview

This project demonstrates how **Artificial Intelligence can automate IT Helpdesk operations** by reducing manual effort and improving response time.

In traditional IT environments, helpdesk teams handle repetitive user queries such as:

* Printer not working
a/
* Email issues
* Password reset

Most of these issues already have documented solutions in **FAQ articles**.

👉 The goal of this project is to build a system that:

* Understands user queries in natural language
* Matches them with similar past questions
* Returns the most relevant FAQ automatically

---

## Problem Statement

### Traditional Helpdesk Challenges

* Repetitive queries
* Manual effort required
* Slow response time
* High operational cost

Even though answers exist in FAQs, users:

* Don’t know where to search
* Can’t phrase queries correctly

---

## Solution Approach (AI-Based Helpdesk)

We use a **Natural Language Processing (NLP) model** to automate this process.

### Workflow

1. User submits a query (in natural language)
2. System processes the query
3. Model finds the most similar question from dataset
4. Corresponding FAQ article is retrieved
5. Answer is returned to user

---

## Dataset Structure

a/
The dataset contains:

| Question               | FAQ Article           |
| ---------------------- | --------------------- |
| How to print document? | Printing Guide        |
| Printer not working    | Printing Guide        |
a/
| Email not sending      | Email Troubleshooting |

👉 Multiple questions can map to the same FAQ article.

---

## Model Logic (Core Idea)

The model does NOT directly generate answers.

👉 Instead, it follows:

```
User Question → Find Similar Question → Return FAQ
```

### Example

User Input:

```
My printer is not responding
```

Model Match:

```
Printer not working
```

Output:

```
Printing Guide FAQ
```



## 🔍 Key Technologies Used

### 1. Natural Language Processing (NLP)

* Understands user queries
* Converts text into numerical format

### 2. Similarity Matching

* Finds closest meaning between questions
* Not based on exact keyword match

## 🏗️ Implementation Steps

### Step 1: Prepare Dataset

* Collect FAQ questions
* Map them to FAQ articles

### Step 2: Preprocess Data

* Clean text
* Convert to numerical vectors

a/
### Step 3: Train Model

* Learn relationships between similar questions

### Step 4: Prediction

* Accept new user query
* Find closest match
* Return FAQ

## 📊 Example Use Case

User Query:

```
I cannot take print
```

System Response:

```
Showing solution from: Printing Guide
```



# Use Case 2: Automatic Helpdesk using LSA & LSI

## Overview

 how **Applied AI for ITOps** can be used to build an **automatic/self-service helpdesk system** using:

* Latent Semantic Analysis (LSA)
* Latent Semantic Indexing (LSI)

The goal is to automatically understand user issues (text) and suggest solutions by finding similar past tickets.



## Problem Statement

Machines do not understand human language directly.

Example:

* "VPN not working"
* "Unable to connect to VPN"

For humans → same meaning ✅
For machines → different text ❌

So we need to convert **text → numeric representation**.

## Step 1: Text to Numeric Conversion

We convert tickets into vectors (numbers) so ML models can process them.

Example:

```
"VPN not working" → [0.2, 0.8, 0.1]
"Cannot connect VPN" → [0.21, 0.75, 0.12]
```


## What is LSA (Latent Semantic Analysis)?

LSA helps the system understand the **hidden meaning (semantics)** of text.

### Key Idea:

Even if words are different, meaning can be similar.

Examples:

* "not working" ≈ "cannot connect"
a/
* "error" ≈ "failure"

👉 LSA focuses on **intent, not exact words**.

## What is LSI (Latent Semantic Indexing)?

LSI is used to **store and search** documents using LSA-based understanding.

### Key Idea:

* Builds an index of all tickets
* Enables fast similarity search

👉 LSI = search engine for semantic data

## End-to-End Workflow

### 1. Collect Historical Tickets

```
VPN not working
a/
Email not sending
Laptop slow
```

### 2. Apply LSA (Vectorization)

Convert all tickets into numeric vectors.

### 3. Build Index using LSI

Store vectorized tickets in a searchable format.

**To create LSI Model over this processed documents there are multiple steps to must follow**

#### 3.1 Create dictionary

- We need to create a dictionary based on the document vectors.

- The dictionary is a unique list of word found in this doc format.

- To do this, we used `corpora.dictionary` method.

- This `corpora.dictoinary` will generates the dictionary with words and corresponding identifiers.

![alt text](cd.png)

- This is what we want, all unique words has printed with unique identifiers numbers.

#### 3.2 doc2bow method

- We need to convert doc vectors into `corpus` based on the identifiers in the dictionary.

- We will use `doc2bow` method to converts this doc vectors (dictionary based word and its index) into this corpus.

![alt text](doc2bow.png)

- mac (1,1) - first number 1 is a identifiers in this dictionary, second number 1 is total time this word is repeated int this docs.


#### 3.3 Similarity Index

- To create LSI Model we will use `LsiModel` method

- To make and search similarity we will use `MetrixSimilarity` method

![alt text](lsim.png)

- `This is created similarity for all docs with each others`.

- `1st dictionary tells, This docs have created similarity with other docs like doc2 to docn from doc1`.

- `2nd dictionary tells, This docs have created similarity with other docs like doc1 , doc3 to docn with this docs docs2`.



a/
### 4. User Raises Query

```
"I can't connect to VPN"
```

### 5. Similarity Matching

System finds closest match:

```
"VPN not working"
```

### 6. Suggest Solution

```
- Restart VPN
- Check credentials
```

## Architecture Flow

User Query → Text Processing → LSA (Vectorization) → LSI Index → Similarity Search → Solution Recommendation


## Recommending FAQs

- Now user will ask questions.

- This question should look for similarity in this FAQs URL Docs

- For that we will create dictionary for this users questions.

- In shorts, we will follow same process as we did earlier for .csv file but at this time we will do for user's questions.

![alt text](uq.png)