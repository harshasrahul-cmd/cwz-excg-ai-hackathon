# Challenges

## Overview

Participants choose one of three predefined challenges. Each challenge defines a climate problem and a set of success criteria. Teams are free to approach the problem however they choose — the brief defines the problem, not the solution.

---

## Challenge Status

| # | Title | Track | Brief Status | Published |
|---|-------|-------|-------------|-----------|
| 01 | Climate Intelligence | Generative AI | Complete | Yes |
| 02 | Climate Observer | Computer Vision | Complete | Yes |
| 03 | Climate Optimizer | Predictive AI | Complete | Yes |

---

## Challenge 01 — Climate Intelligence

**Track:** Generative AI

### Problem Statement

Climate affects all of us. But understanding what we can actually do about it is hard.

Switch energy provider or stick with the current one? Does your business comply with the latest regulations — or not? Which government grants are available, and do you qualify? The answers exist somewhere, buried in government reports, legal databases, and scientific datasets that most people will never read.

The challenge is to use AI to close that gap. Build a tool that takes the complexity out of climate action — something that can read the data, understand the question, and give a real person a clear, trustworthy answer they can act on.

### Data Available

The following open-source datasets are suggested as starting points. You are not limited to these — use whatever sources best support your solution.

- **[Hugging Face — Climate Datasets](https://huggingface.co/datasets?search=climate)** — A curated collection of climate-related datasets on the Hugging Face Hub, including policy documents, emissions records, and climate Q&A corpora ready for use with LLMs.
- **[Our World in Data — Climate & Energy](https://ourworldindata.org/co2-and-greenhouse-gas-emissions)** — High-quality global and national datasets on CO2 emissions, fossil fuels, and renewable energy transitions.
- **[Climate Policy Radar](https://app.climatepolicyradar.org)** — A searchable database of 30,000+ national climate laws, policies, and international agreements.
- **[EDGAR](https://edgar.jrc.ec.europa.eu)** — Independent emission estimates for greenhouse gases and air pollutants for all world countries.
- **[World Bank Climate Change Knowledge Portal](https://climateknowledgeportal.worldbank.org)** — Global data on historical and future climate vulnerabilities, impacts, and country-level profiles.
- **[EUR-Lex — EU Climate & Energy Law](https://eur-lex.europa.eu/collection/eu-law/leg-act/climate-change.html)** — The official EU law database covering climate directives, the EU ETS, Fit for 55 package, and the European Green Deal legislation.
- **[European Environment Agency (EEA)](https://www.eea.europa.eu/data-and-maps)** — Environmental data, indicators, and country-level progress reports across EU member states.
- **[EU Taxonomy Navigator](https://ec.europa.eu/sustainable-finance-taxonomy)** — The EU's classification system for sustainable economic activities, relevant for green investment and business compliance.
- **[US EPA Environmental Data](https://www.epa.gov/data)** — US federal emissions data, environmental regulations, and compliance guidance from the Environmental Protection Agency.
- **[eCFR — US Federal Environmental Regulations](https://www.ecfr.gov/current/title-40)** — The live, searchable version of Title 40 of the US Code of Federal Regulations covering environmental protection.
- **[opendata.swiss](https://opendata.swiss/en)** — The primary hub for Swiss environmental data, including energy and waste management across all 26 cantons.
- **[MeteoSwiss Data Portal](https://www.meteoswiss.admin.ch/services-and-publications/service/open-government-data.html)** — Historical and projected climate/weather data for localised risk assessment within Switzerland.
- **[Fedlex — Swiss Environmental Law](https://www.fedlex.admin.ch/en/home)** — The official repository for Swiss federal acts and ordinances related to energy and the environment.

### Data Integration

Your solution must demonstrate that the AI is grounded in real data — not generating responses from training knowledge alone. **"Data integration" is intentionally broadly defined** and includes any of the following approaches:

- Calling a dataset's public API or downloading a structured file (CSV, JSON) and referencing it in prompts
- Retrieval-Augmented Generation (RAG) using a vector store
- Structured prompting with pre-loaded excerpts from a dataset
- Web search grounding against one of the listed sources

A full RAG pipeline is not required. A team that retrieves a relevant CSV row and passes it to an LLM with a well-designed prompt is meeting this requirement. What matters is that the AI's responses are traceable to a real source — not that the implementation is architecturally complex.

### Expected Output

- **Functional Prototype** — A web or mobile application (e.g. a Streamlit dashboard or chat interface) that utilises an LLM.
- **Data Integration** — Demonstration that the AI is grounding responses in at least one of the provided datasets using any of the integration approaches above.
- **User Persona Scenario** — A clear demonstration of how a specific user (e.g. a business owner or local student) gains value from the tool.
- **Technical Documentation** — A brief overview of the architecture, including which dataset(s) are used and how.

### Demonstrating Reliability

Rather than documenting hallucination mitigation in the abstract, your presentation must include a **live demonstration of at least one of the following**:

- The tool declines to answer a question that falls outside the scope of its grounding data, rather than fabricating a response
- The tool presents an answer with an explicit citation or uncertainty qualifier (e.g. *"According to Fedlex SR 814.01, your business is required to..."* or *"Based on opendata.swiss energy data for your canton, the available grants are..."*)
- The tool flags when a user's query cannot be answered with confidence and suggests an alternative source

This will be evaluated by judges during the 5-minute presentation.

### Success Criteria

- **Trust & Accuracy** — The tool provides factually grounded information, with responses traceable to the source data.
- **Localisation** — The solution demonstrates an ability to handle regional context where relevant (e.g. a specific EU directive, US federal regulation, or Swiss cantonal policy).
- **Accessibility** — The UI/UX simplifies complex concepts for non-technical users.
- **Impact Potential** — The degree to which the tool could realistically lead to measurable climate action or improved policy compliance.

---

## Challenge 02 — Climate Observer

**Track:** Computer Vision

### Problem Statement

The data to monitor our planet exists. The problem is that nobody can read it fast enough.

Satellites photograph every corner of the Earth every few days. Cameras watch our cities around the clock. Thermal sensors measure heat our eyes can't see. But the sheer volume of imagery — from orbit to street corner — makes manual monitoring impossible. Illegal logging happens between satellite passes. Solar installations multiply faster than governments can count them. Urban neighbourhoods become heat traps while the measurements that could trigger action go unprocessed.

The challenge is to use Computer Vision to do what humans can't — automatically process raw imagery and sensor data, extract what matters, and turn it into something a conservationist, urban planner, or climate auditor can act on.

### Data Available

The following datasets are suggested as starting points. They lean towards satellite and aerial imagery, but any visual or sensor data source is equally valid — ground-level camera feeds, thermal imaging, LiDAR, and more. Use whatever best supports your solution.

- **[Hugging Face — Earth Observation Datasets](https://huggingface.co/datasets?search=satellite)** — A growing collection of labelled satellite and aerial imagery datasets on the Hugging Face Hub, including datasets for land cover classification, deforestation detection, and flood mapping.
- **[Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/catalog)** — Microsoft's open geospatial data platform with petabytes of environmental and climate data, including Sentinel-2, Landsat, and NAIP imagery, all accessible via a unified API.
- **[Sentinel Hub Open Data](https://www.sentinel-hub.com/explore/data/)** — Access to Sentinel-1, Sentinel-2, and Landsat imagery. Sentinel-2 is the gold standard for global vegetation and land-use monitoring.
- **[Google Earth Engine Catalog](https://developers.google.com/earth-engine/datasets)** — A massive collection of earth observation data including the MODIS dataset for monitoring thermal anomalies and urban heat.
- **[Dynamic World](https://dynamicworld.app)** — A near real-time, 10-metre resolution global land use/land cover dataset produced by Google and World Resources Institute.
- **[Global Forest Watch](https://www.globalforestwatch.org/topics/data/)** — Open datasets focused on forest change, tree cover loss, and satellite-based fire alerts.
- **[DeepSolar Dataset](http://web.stanford.edu/group/deepsolar/home)** — A public database of solar installations identified via deep learning, useful for benchmarking solar adoption tracking.
- **[FLIR Thermal Dataset](https://www.flir.com/oem/adas/adas-dataset-form/)** — A well-documented collection of thermal infrared imagery free for research use, covering pedestrian, vehicle, and environmental scenes. Useful for ground-level heat detection and urban thermal analysis.
- **[swisstopo — Free Geodata](https://www.swisstopo.admin.ch/en/geodata/maps.html)** — High-resolution aerial imagery (SWISSIMAGE), digital surface models, and land-use data for all of Switzerland.
- **[Swiss Territorial Data (opendata.swiss)](https://opendata.swiss/en)** — Includes specific layers for Swiss solar potential, forest boundaries, and building footprints across all cantons.

### Expected Output

- **Detection Pipeline** — A functional Computer Vision model or script (e.g. using PyTorch, TensorFlow, or OpenCV) that processes imagery or sensor data — from any source — to identify a specific environmental feature or change.
- **Insight Dashboard** — A visual output — map or chart — showing the results of the analysis (e.g. *"Solar panels detected in District X"* or *"Estimated forest loss in Region Y"*).
- **Approach Summary** — A brief explanation of your method: what you are detecting, what data you used, and how you checked whether it was working. No specific architecture is required — what matters is that your approach is intentional and you can explain it.
- **User Scenario** — A clear demonstration of who would use this tool and what decision they could make with the output (e.g. a forest ranger, a city council, a carbon auditor).

### Demonstrating Reliability

Computer Vision models fail in predictable ways — clouds obscure imagery, shadows mimic objects, seasonal changes confuse classifiers. Your presentation must include a **live demonstration of at least one of the following**:

- The tool correctly rejects or flags a known false positive (e.g. a skylight identified as a solar panel, a cloud misread as a deforested patch)
- The tool displays a confidence score or uncertainty indicator alongside its output, rather than presenting results as absolute
- The tool identifies a limitation of its detection (e.g. *"results in high-cloud-cover regions should be treated as estimates"*) and communicates this clearly to the user

This will be evaluated by judges during the 5-minute presentation.

### Success Criteria

- **Detection Accuracy** — The model correctly identifies its target feature and demonstrates awareness of where it may fail.
- **Actionability** — The output provides a clear metric that a real decision-maker could act upon — not just a pretty visualisation.
- **Data Efficiency** — Given the 7-hour time constraint, teams are judged on how effectively they worked with the available data, not on model sophistication. A well-applied pre-trained model with thoughtful fine-tuning is valued equally to a custom architecture.
- **Scalability** — The solution demonstrates or credibly describes how it could be applied beyond the sample area used in the demo.

---

## Challenge 03 — Climate Optimizer

**Track:** Predictive AI

### Problem Statement

We know roughly what needs to happen to hit net zero. The hard part is working out exactly how — and when — to make it happen.

Energy grids must balance supply and demand in real time, but renewable output is intermittent and hard to predict. Buildings account for roughly 40% of global energy consumption, yet most operate on fixed schedules with no awareness of what the grid is doing. EV charging is growing exponentially, but uncoordinated charging creates demand spikes that push grids back to fossil fuels at precisely the wrong moment. In each case, the data to make better decisions already exists — the missing piece is a system intelligent enough to use it.

The challenge is to use Predictive AI to find the optimum. Take messy, real-world data about energy systems, carbon output, and demand patterns and produce a recommendation that is faster, broader, and more accurate than any human planner working alone.

### Data Available

The following datasets are suggested as starting points. You are not limited to these — use whatever sources best support your solution.

- **[Hugging Face — Energy & Forecasting Datasets](https://huggingface.co/datasets?search=energy)** — A collection of energy consumption, demand forecasting, and grid datasets on the Hugging Face Hub, ready for use with ML models.
- **[ENTSO-E Transparency Platform](https://transparency.entsoe.eu)** — The authoritative source for European electricity grid data: generation by fuel type, cross-border flows, load forecasts, and actual demand — updated in near real time.
- **[Electricity Maps](https://www.electricitymaps.com/data-portal)** — Real-time and historical carbon intensity of electricity grids across 50+ countries, broken down by energy source.
- **[Open Power System Data](https://open-power-system-data.org)** — Cleaned and harmonised European electricity system data including renewables generation, conventional plant output, and national load profiles.
- **[NREL — National Renewable Energy Laboratory](https://data.nrel.gov)** — US solar and wind resource data, energy system modelling tools, and EV charging behaviour datasets.
- **[Copernicus Climate Change Service](https://cds.climate.copernicus.eu)** — European climate reanalysis and seasonal forecasting data, useful for renewable energy yield prediction and demand modelling.
- **[EU Building Stock Observatory](https://building-stock-observatory.ec.europa.eu)** — European building energy performance data including consumption benchmarks, renovation rates, and energy poverty indicators.
- **[Swiss Federal Office of Energy — SFOE](https://www.bfe.admin.ch/bfe/en/home/supply/statistics-and-geodata/energy-statistics.html)** — Swiss national energy statistics covering electricity generation, consumption by sector, and renewable capacity.
- **[opendata.swiss — Energy](https://opendata.swiss/en/dataset?q=energy)** — Swiss cantonal and municipal energy data including smart meter consumption profiles and grid infrastructure datasets.

### Data Integration

Your solution must demonstrate that predictions or recommendations are grounded in real data — not generated from model assumptions alone. **"Data integration" is intentionally broadly defined** and includes any of the following approaches:

- Pulling live or historical data from an API and feeding it into a model
- Training or fine-tuning a forecasting model on a downloaded dataset
- Using structured data to constrain or validate model outputs
- Combining multiple datasets to build a richer feature set

A team that downloads a grid carbon intensity CSV, builds a simple forecasting model, and uses it to recommend an optimal EV charging window is fully meeting this requirement. What matters is that the output is traceable to real data — not that the model is sophisticated.

### Expected Output

- **Predictive Model or Optimisation Engine** — A working implementation (e.g. a time-series forecasting model, a scheduling algorithm, or a reinforcement learning agent) that produces a concrete recommendation or prediction from real data.
- **Insight Dashboard** — A visual output showing the model's predictions and the impact of its recommendations (e.g. *"Shifting EV charging to 02:00–05:00 reduces carbon emissions by an estimated X kg"*).
- **Approach Summary** — A brief explanation of your method: what you are predicting or optimising, what data you used, and how you validated the output. No specific algorithm is required — what matters is that your approach is intentional and you can explain it.
- **User Scenario** — A clear demonstration of who would use this tool and what decision they could make with the output (e.g. a building facilities manager, a grid operator, a fleet manager).

### Demonstrating Reliability

Predictive models fail when conditions fall outside their training data — an unexpected heatwave, a sudden drop in wind generation, an anomalous demand spike. Your presentation must include a **live demonstration of at least one of the following**:

- The model displays a confidence interval or uncertainty range alongside its prediction, rather than presenting a single number as fact
- The model flags when input conditions are unusual or fall outside the range of its training data, and adjusts its recommendation accordingly
- The model is shown handling an edge case (e.g. a sudden renewable shortfall or demand spike) and produces a sensible, conservative response rather than a confident wrong answer

This will be evaluated by judges during the 5-minute presentation.

### Success Criteria

- **Prediction Quality** — The model produces outputs that are plausible, data-grounded, and accompanied by an honest assessment of their reliability.
- **Actionability** — The recommendation is specific enough for a real decision-maker to act on — not just a trend visualisation.
- **Data Efficiency** — Given the 7-hour time constraint, teams are judged on how effectively they used the available data, not on model complexity. A well-applied pre-trained forecasting model with thoughtful feature engineering is valued equally to a custom architecture.
- **Impact Potential** — The degree to which the tool could realistically reduce carbon emissions or improve energy efficiency if deployed at scale.
