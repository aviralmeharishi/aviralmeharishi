<div align="center">

<img src="assets/hero.svg" alt="Aviral Meharishi, AI engineer" width="100%">

<p><b><a href="#featured-india-aqi">Featured</a> &nbsp;·&nbsp; <a href="#projects">Projects</a> &nbsp;·&nbsp; <a href="#a-closer-look">A closer look</a> &nbsp;·&nbsp; <a href="#practice">Practice</a> &nbsp;·&nbsp; <a href="#skills">Skills</a> &nbsp;·&nbsp; <a href="#get-in-touch">Contact</a></b></p>

<img src="assets/stats.svg" alt="7 live apps, 16 ML projects, 15 datasets explored, 4 SQL case studies" width="100%">

<br>

<a href="https://github.com/aviralmeharishi"><picture><source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=aviralmeharishi&amp;background=0D1117&amp;border=30363D&amp;stroke=30363D&amp;ring=7DD3FC&amp;fire=FB8C00&amp;currStreakNum=E6EDF3&amp;sideNums=7DD3FC&amp;currStreakLabel=7DD3FC&amp;sideLabels=94A3B8&amp;dates=8B949E&amp;border_radius=14"><img src="https://streak-stats.demolab.com/?user=aviralmeharishi&amp;background=FFFFFF&amp;border=D0D7DE&amp;stroke=D0D7DE&amp;ring=0284C7&amp;fire=FB8C00&amp;currStreakNum=1F2328&amp;sideNums=0284C7&amp;currStreakLabel=0284C7&amp;sideLabels=57606A&amp;dates=656D76&amp;border_radius=14" alt="Aviral Meharishi GitHub Streak Stats" width="68%"></picture></a>

</div>

Most of my projects have a live app, and every README says plainly what the model can and cannot do.

## Featured: India AQI

**Delhi's air, from raw government sensor data to a tested conclusion.** I downloaded daily readings from 39 stations, cleaned them, built the AQI myself on the Indian CPCB scale, and then checked what the data does and does not support.

<p align="center"><a href="https://github.com/aviralmeharishi/India-AQI-Analysis"><img src="https://raw.githubusercontent.com/aviralmeharishi/India-AQI-Analysis/main/delhi/assets/monthly-aqi.png" width="90%" alt="Delhi average AQI by month: worst in November and December"></a></p>

- **29 of 30 days** in Nov 2025 were "Very Poor" or worse (AQI above 300).
- **Oct to Nov 2026 was cleaner** than 2025: 42% of days above 300 against 67% (Mann-Whitney p = 0.0115).
- **The weekday does not matter** (Kruskal p = 0.986).
- **"Tomorrow = today" beat a Random Forest and KNN** at predicting next-day PM2.5. I report that as a result and not as a failure.

[Read the analysis](https://github.com/aviralmeharishi/India-AQI-Analysis/blob/main/delhi/ANALYSIS.md) &nbsp;·&nbsp; [Open the repo](https://github.com/aviralmeharishi/India-AQI-Analysis) &nbsp;·&nbsp; [Run it for your own city](https://github.com/aviralmeharishi/India-AQI-Analysis/tree/main/template)

## Projects

<p align="center">
<a href="https://cardiolens-cardiovasculardiseasepredictor-iazx9keugjtd4wjyuxbg.streamlit.app/"><img src="assets/card-cardiolens.svg" width="49%" alt="Cardiolens"></a>
<a href="https://job-genie.streamlit.app/"><img src="assets/card-job-genie.svg" width="49%" alt="Job Genie"></a>
</p>

<p align="center">
<a href="https://documind-aviral.streamlit.app/"><img src="assets/card-documind.svg" width="49%" alt="DocuMind"></a>
<a href="https://bodyscope.streamlit.app/"><img src="assets/card-bodyscope.svg" width="49%" alt="BodyScope"></a>
</p>

<p align="center">
<a href="https://hotelroomcancellationprediction.streamlit.app/"><img src="assets/card-inn-hotel.svg" width="49%" alt="INN Hotel"></a>
<a href="https://mindcheck-whxhq4grx9xlzqpgfze8ku.streamlit.app/"><img src="assets/card-mindcheck.svg" width="49%" alt="MindCheck"></a>
</p>

<p align="center">
<a href="https://ngo-country-status-by-aviral.streamlit.app/"><img src="assets/card-help-ngo.svg" width="49%" alt="HELP-NGO"></a>
<a href="https://github.com/aviralmeharishi/sentiment-analysis"><img src="assets/card-union-budget.svg" width="49%" alt="Union Budget"></a>
</p>

<sub>Each card opens the live app (Union Budget opens the write-up). Code: [Cardiolens](https://github.com/aviralmeharishi/Cardiolens-cardiovascular_disease_predictor) · [Job Genie](https://github.com/aviralmeharishi/job-genie) · [DocuMind](https://github.com/aviralmeharishi/DocuMind) · [BodyScope](https://github.com/aviralmeharishi/bodyscope-your_ai_health_companion) · [INN Hotel](https://github.com/aviralmeharishi/inn-hotel-room-cancellation-prediction-app) · [MindCheck](https://github.com/aviralmeharishi/MindCheck) · [HELP-NGO](https://github.com/aviralmeharishi/help-ngo) · [Union Budget](https://github.com/aviralmeharishi/sentiment-analysis)</sub>

## A closer look

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/aviralmeharishi/Cardiolens-cardiovascular_disease_predictor/main/assets/blood_group_trap_dark.png"><img src="https://raw.githubusercontent.com/aviralmeharishi/Cardiolens-cardiovascular_disease_predictor/main/assets/blood_group_trap.png" width="55%" alt="Heart disease rate by blood group: blood group O has zero cases"></picture></p>

While building Cardiolens I found that blood group O had **zero** heart-disease cases in 124,025 people. A model that used it looked much better (AUC 0.84 to 0.93) and was wrong. I removed it and rebuilt the model. Checking the data before trusting it is the habit I care about most.

## Practice

- [**Machine Learning**](https://github.com/aviralmeharishi/machine-learning): 16 end-to-end projects in classification, regression and clustering.
- [**Data Explorations**](https://github.com/aviralmeharishi/Data-Explorations): 15 real datasets taken from clean-up to findings, including Lok Sabha 2024 seat maps.
- [**SQL Case Studies**](https://github.com/aviralmeharishi/sql): four MySQL business case studies, up to window functions and CTEs.
- [**India AQI**](https://github.com/aviralmeharishi/India-AQI-Analysis): one notebook that turns raw sensor data into a daily AQI, charts, tests and a prediction for any city.
- [**ETL**](https://github.com/aviralmeharishi/etl-extract_transform_load), [**Excel**](https://github.com/aviralmeharishi/projects-on-excel) and [**Dashboarding**](https://github.com/aviralmeharishi/dashboarding) (Power BI).

## Skills

<img src="assets/skills.svg" alt="Python, pandas, SQL, scikit-learn, XGBoost, LightGBM, Gemini API, RAG, NLP, Streamlit, Power BI, Excel" width="100%">

## Right now

Taking the AQI notebook to more Indian cities, filling the last gaps in the Union Budget analysis, and building more LLM and NLP projects.

## Get in touch

Questions about a project, or want to talk data and ML? LinkedIn is the quickest way to reach me.

<a href="https://www.linkedin.com/in/aviralmeharishi"><img src="assets/contact-linkedin.svg" width="190" alt="LinkedIn"></a>&nbsp;
<a href="https://drive.google.com/file/d/1FtDDixcriYjhBAfrsF_CjidAteWHd06-/view?usp=drive_link"><img src="assets/contact-resume.svg" width="190" alt="Resume"></a>&nbsp;
<a href="mailto:aviralmeharishi@gmail.com"><img src="assets/contact-email.svg" width="190" alt="Email"></a>
