
## Choosing the Best ML algorithm for WGI Dataset
![Best ML algorithm for WGI Dataset](../assets/algo_compare.png)

|  | Model | Avg MSE | Std MSE | Avg R2 Score | Std R2 Score |
| --- | --- | --- | --- | --- | --- |
| 2 | Random Forest Regressor | 5.705386 | 1.291602 | 0.913694 | 0.014453 |
| 4 | XGBoost Regressor | 6.827158 | 1.251328 | 0.896537 | 0.013346 |
| 3 | Gradient Boosting Regressor | 10.758550 | 1.499763 | 0.836626 | 0.014074 |
| 0 | Linear Regression | 17.962252 | 1.664635 | 0.726668 | 0.012377 |
| 1 | Ridge Regression | 17.965961 | 1.677936 | 0.726625 | 0.012442 |

_Average Performance Summary (Over 20 Seeds) [including `time` feature]_


|  | Model | Avg MSE | Std MSE | Avg R2 Score | Std R2 Score |
| --- | --- | --- | --- | --- | --- |
| 2 | Random Forest Regressor | 5.944423 | 1.262205 | 0.909988 | 0.014180 |
| 4 | XGBoost Regressor | 7.076411 | 1.229565 | 0.892742 | 0.012777 |
| 3 | Gradient Boosting Regressor | 10.774314 | 1.489884 | 0.836419 | 0.013500 |
| 0 | Linear Regression | 17.984480 | 1.666292 | 0.726330 | 0.012317 |
| 1 | Ridge Regression | 17.988527 | 1.679507 | 0.726282 | 0.012387 |

_Average Performance Summary (Over 20 Seeds) [without `time` feature]_


**Observation** :- Using `time` is contributing modest but in every seed consitently. Finalizing Random Forest Algorithm for the further result prediction.
