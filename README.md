# Supply Chain Risk Management and Resilience Optimization

An interactive Streamlit-based decision-support laboratory for examining supply-chain vulnerabilities, simulating disruption scenarios, and comparing resilience strategies under uncertainty.

The application brings together risk assessment, Monte Carlo simulation, inventory and shortage modelling, cost analysis, and resilience-strategy comparison. It is designed to help users understand how disruptions propagate through a supply chain and how alternative mitigation decisions can influence operational and financial outcomes.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Objectives](#objectives)
- [Key Capabilities](#key-capabilities)
- [Analytical Methodology](#analytical-methodology)
- [Resilience Strategy Analysis](#resilience-strategy-analysis)
- [How to Use the Application](#how-to-use-the-application)
- [Technology Stack](#technology-stack)
- [Installation and Local Execution](#installation-and-local-execution)
- [Deployment](#deployment)
- [Potential Applications](#potential-applications)
- [Interpretation and Limitations](#interpretation-and-limitations)
- [Intellectual Property and Usage](#intellectual-property-and-usage)
- [Author](#author)

---

## Project Overview

Modern supply chains operate in environments characterized by demand uncertainty, supplier dependencies, transportation constraints, lead-time variability, and external disruptions. Events such as supplier failures, geopolitical tensions, natural disasters, logistics interruptions, and sudden changes in demand can affect material availability, service levels, operating costs, and business continuity.

This application provides an interactive environment in which users can explore these challenges through configurable scenarios. It supports the analysis of disruption exposure and the comparison of resilience strategies using simulation-based decision support.

Rather than treating resilience as a purely qualitative concept, the application encourages users to examine its operational and economic implications through measurable outcomes.

## Objectives

The principal objectives are to:

1. Examine supply-chain exposure to operational and external risks.
2. Represent uncertainty in disruption-related parameters.
3. Simulate possible operational outcomes under alternative scenarios.
4. Assess the consequences of disruptions for inventory, shortages, and costs.
5. Compare resilience strategies using consistent scenario assumptions.
6. Support evidence-informed managerial discussion and decision-making.

## Key Capabilities

### 1. Supply-Chain Risk Assessment

Explore the factors that can make a supply chain vulnerable to disruption. Risk parameters can be varied to examine how changes in disruption likelihood, severity, or operational conditions affect the system.

### 2. Monte Carlo Disruption Simulation

Use repeated simulation trials to represent uncertainty and examine a range of possible outcomes rather than relying on a single deterministic estimate. The resulting distributions help users investigate variability and downside exposure.

### 3. Inventory and Shortage Modelling

Examine how disruption scenarios can affect inventory availability and the ability to satisfy demand. The analysis helps illustrate the relationship between inventory buffers, supply interruptions, and shortage exposure.

### 4. Cost and Operational Impact Analysis

Evaluate the potential cost implications of disruption scenarios and mitigation choices. Relevant measures may include disruption-related costs, inventory-related costs, shortage consequences, and overall scenario cost, as represented in the application.

### 5. Resilience Strategy Comparison

Compare alternative mitigation approaches under a common scenario framework. This enables users to examine the trade-offs between resilience benefits and the resources required to achieve them.

### 6. Interactive Decision Support

The Streamlit interface allows users to modify scenario assumptions and observe how the analytical outputs change. This makes the application suitable for experimentation, classroom discussion, and managerial what-if analysis.

---

## Analytical Methodology

The application follows a simulation-oriented decision-support approach.

### Step 1: Define the scenario

The user specifies the relevant supply-chain and disruption assumptions through the application interface.

### Step 2: Represent uncertainty

Uncertain disruption conditions are represented through simulation parameters. This allows the model to explore multiple plausible realizations of the scenario.

### Step 3: Run Monte Carlo simulation

The simulation is repeated across multiple trials. Each trial represents one possible realization of the uncertain operating environment.

### Step 4: Evaluate operational consequences

The simulated disruption conditions are translated into operational consequences, including inventory availability and shortage-related effects, according to the model implemented in the application.

### Step 5: Estimate economic implications

The application evaluates the cost consequences associated with the simulated scenarios and selected resilience choices.

### Step 6: Compare resilience alternatives

The outcomes of alternative strategies can be compared to understand their relative effects on disruption exposure, operational performance, and cost.

**Important methodological distinction:** This application is a simulation-based decision-support tool. Strategy comparison should not be interpreted as proof that a mathematically global-optimal strategy has been found unless a formal optimization model and solver are explicitly implemented for that purpose.

---

## Resilience Strategy Analysis

Supply-chain resilience can be improved through several types of managerial intervention. Depending on the options implemented in the application, users can investigate approaches such as:

- **Inventory buffering:** maintaining additional inventory to absorb supply interruptions.
- **Supplier diversification:** reducing dependence on a single source of supply.
- **Alternative sourcing:** considering alternate supply arrangements when a disruption occurs.
- **Capacity or flexibility measures:** increasing the ability to respond to changes in supply or demand.
- **Scenario-specific mitigation:** examining how different interventions perform under different disruption conditions.

The purpose of strategy comparison is to make trade-offs visible. A strategy that reduces shortage exposure may require higher inventory or sourcing expenditure. The appropriate decision therefore depends on the relative importance of service continuity, cost, risk tolerance, and operational constraints.

*The exact strategy choices and quantitative measures available are determined by the current application implementation.*

---

## How to Use the Application

1. Open the deployed Streamlit application, or run it locally using the instructions below.
2. Review the scenario parameters and the explanatory information presented in the interface.
3. Configure the supply-chain and disruption assumptions.
4. Select or configure the resilience alternatives available in the application.
5. Run the simulation or analysis.
6. Examine the resulting risk, inventory, shortage, and cost outputs.
7. Compare the outcomes across scenarios and strategies.
8. Repeat the analysis with different assumptions to understand sensitivity and trade-offs.

For meaningful comparisons, change one group of assumptions at a time where practical. Keep the simulation settings consistent when comparing alternative strategies.

---

## Technology Stack

The application is built around the Python ecosystem and Streamlit.

| Component | Purpose |
|---|---|
| Python | Application logic and analytical computations |
| Streamlit | Interactive web application interface |
| NumPy | Numerical computation and simulation support |
| Pandas | Tabular data handling, where used |
| Plotting libraries | Visual presentation of analytical results, as implemented |

The precise dependencies are defined in `requirements.txt`. The table describes the principal technology roles and should not be treated as an exhaustive dependency manifest.

---

## Installation and Local Execution

### Prerequisites

- Python 3.10 or a compatible version supported by the dependencies
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/JaydipSen/Supply_Chain_Risk_Management_and_Resilience_Optimization.git
cd Supply_Chain_Risk_Management_and_Resilience_Optimization
```

### 2. Create a virtual environment

**Windows (PowerShell or Command Prompt):**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Launch the application

If the main Streamlit file is named `app.py` and is located in the repository root:

```bash
streamlit run app.py
```

If the application entry-point filename or location differs in the current repository version, use the corresponding path.

---

## Deployment

The application can be deployed using [Streamlit Community Cloud](https://streamlit.io/cloud).

General deployment procedure:

1. Push the project files to a GitHub repository.
2. Sign in to Streamlit Community Cloud.
3. Select **Create app**.
4. Choose the GitHub repository and the intended branch.
5. Specify the correct path to the Streamlit entry-point file (for example, `app.py` if it is in the repository root).
6. Deploy the application.

Ensure that `requirements.txt` is committed to the selected branch and that the configured main-file path matches the actual repository structure. A mismatch between the configured entry point and the location of the Python file can prevent deployment even when the file is visible on GitHub.

---

## Potential Applications

### Academic and Teaching Use

- Demonstrating supply-chain risk and resilience concepts.
- Introducing Monte Carlo simulation and uncertainty analysis.
- Exploring inventory and shortage trade-offs.
- Supporting case-based learning in Operations Management and Supply Chain Management.
- Encouraging discussion of risk mitigation and business continuity.

### Managerial and Analytical Use

- Conducting preliminary what-if analysis.
- Comparing alternative mitigation scenarios.
- Exploring the cost implications of resilience interventions.
- Communicating the operational consequences of disruption uncertainty.
- Structuring discussions about supply-chain preparedness.

The application is intended to support analysis and learning. It is not a substitute for organization-specific risk assessment, validated operational data, or expert supply-chain planning.

---

## Interpretation and Limitations

Simulation outputs are conditional on the assumptions, parameter values, and model structure used. They should be interpreted as scenario-based analytical results, not as guaranteed forecasts of future events.

In particular:

- The quality of the results depends on the realism of the input assumptions.
- Simulated probabilities are not automatically equivalent to empirically calibrated real-world probabilities.
- Results based on synthetic or illustrative assumptions should not be presented as observed organizational performance.
- Interactions among suppliers, facilities, transport networks, and demand may be more complex than a simplified model can represent.
- A lower simulated cost in a particular scenario does not necessarily imply a universally superior strategy.
- The application does not replace a full enterprise supply-chain risk management system or a validated optimization model.

For operational deployment, the model should be calibrated and validated using relevant organizational data, documented assumptions, and domain expertise.

---

## Intellectual Property and Usage

This repository is provided for research, educational, and demonstration purposes. Please consult the `LICENSE.md` file in the repository for the applicable terms governing use, modification, and redistribution.

Users who build upon this work are requested to acknowledge the original source appropriately. No claim is made that illustrative simulation results represent actual performance or guaranteed outcomes in a real supply-chain environment.

---

## Author

**Prof. Jaydip Sen**  
Professor of Data Science  
Praxis Business School, Kolkata, India

Research and professional interests include data science, artificial intelligence, machine learning, decision-support systems, optimization, and trustworthy and resilient AI.

GitHub: [https://github.com/JaydipSen](https://github.com/JaydipSen)

---

*Supply Chain Risk Management and Resilience Optimization — an interactive simulation environment for understanding disruption risk, evaluating resilience interventions, and supporting informed supply-chain decisions.*
