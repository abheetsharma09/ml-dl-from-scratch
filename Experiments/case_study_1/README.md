# What makes a nation's population healthier, and which factors matter the most?

We are training a machine learning system that estimates how well a country's social, economic, healthcare and environmental conditions & other factors show its population health outcomes[life expectancy & Mortality rate] including which parameter of the factor. And also testing whether those factors help predict health outcomes in other countries and future years._

## Factors to consider

| Factors (category) | Parameters (indicators) |
| --- | --- |
| Economy | GDP per capita, poverty rate, income inequality |
| Education | Literacy rate, school enrollment, years of schooling |
| Healthcare | Doctors, nurses, hospital beds, health expenditure |
| Child nutrition | Stunting, wasting, overweight |
| Living conditions | Drinking water, sanitation, electricity |
| Environment | PM2.5, CO₂ emissions, clean cooking |
| Lifestyle | Smoking, obesity, tobacco use |
| Demographics | Fertility, population growth, urbanization |
| Disease burden | Tuberculosis, HIV, malaria |
| Governance | Rule of law, corruption, democracy |

## Questions to Answer

| ID | Research question |
| --- | --- |
| RQ1 | Which development indicators best predict life expectancy? |
| RQ2 | Which indicators best predict under-five mortality? |
| RQ3 | Does combining six data sources improve prediction compared with WDI alone? |
| RQ4 | Does the importance of indicators differ between the two health outcomes? |
| RQ5 | Can models generalize to countries they have never seen? |
| RQ6 | Can development indicators predict health outcomes three years into the future? |
| RQ7 | Do the most predictive indicators differ across income groups and regions? |
| RQ8 | Are the findings robust across different models, years and missing-data strategies? |

## 1. Dataset Used

### 1.1 Worldwide Governance Indicators Dataset

Using WBGApi to fetch the data with indicators given below with data from 2010 to 2025 with feature including ISO Contry code `economy` and `time`.
```
indicators = {
    'SP.DYN.LE00.IN': 'life_expectancy',      # Target: Life expectancy at birth (years)
    'NY.GDP.PCAP.CD': 'gdp_per_capita',       # GDP per capita (current US$)
    'SH.XPD.CHEX.GD.ZS': 'health_exp_gdp',    # Current health expenditure (% of GDP)
    'SE.ADT.LITR.ZS': 'literacy_rate',        # Adult literacy rate (%)
    'SP.URB.TOTL.IN.ZS': 'urban_pop_pct',     # Urban population (% of total)
    'SH.H2O.BASW.ZS': 'basic_water_access'    # People using basic drinking water services (%)
}
```

### Missing Values in WBG Dataset
* **`Year`**: 0 missing values (0.00\% missing)
* **`Country Name`**: 0 missing values (0.00\% missing)
* **`Country Code`**: 0 missing values (0.00\% missing)
* **`Access to electricity (% of population)`**: 12 missing values (3.64\% missing)
* **`GDP per capita (constant 2015 US\$)`**: 28 missing values (8.48\% missing)
* **`Labor force, total`**: 42 missing values (12.73\% missing)
* **`Population, total`**: 2 missing values (0.61\% missing)
* **`School enrollment, primary (% gross)`**: 66 missing values (20.00\% missing)

### Preprocessing
Using SimpleImputer with strategy Median to fill the missing values. And dropping the rows where target column values are NaN [271 total values].


### Model Selection: Random Forest Regressor
![Best ML algorithm for WGI Dataset](assets/algo_compare.png)

*   Five algorithms were evaluated: Linear Regression, Ridge Regression, Gradient Boosting, Random Forest, and XGBoost.

*   Each algorithm was evaluated across 20 random seeds from 1 to 20, and the mean and standard deviation of MSE and R² were recorded.

*   Random Forest Regressor achieved the best overall performance, with a mean R² of 0.9099 and mean MSE of 5.9444 when including the time feature. Using `time` is contributing modest but in every seed consitently. For the futher experiments i am not using `time` feature.

*   Based on these experiments, Random Forest Regressor was selected as the leading baseline algorithm for further experiments.

**Check Results** :- [results/model.md](results/model.md)

## Which feature from the WGI Dataset impact the 'Life Expectancy' the most?

![abheetsharma09](assets/model1_results.png)

| Feature | Importance |
| :--- | :---: |
| People using basic drinking water services (%) `basic_water_access` | 65.11% |
| GDP per capita (current US$) `gdp_per_capita` | 20.87% |
| Urban population (% of total) `urban_pop_pct` | 07.19% |
| Current health expenditure (% of GDP) `health_exp_gdp` | 06.16% |
| Adult literacy rate (%) `literacy_rate` | 00.65% |

**Conclusion**:- Basic drinking water services(%) `basic_water_access` is the biggest predictive measure for the Life Expectancy among the other features till now.
