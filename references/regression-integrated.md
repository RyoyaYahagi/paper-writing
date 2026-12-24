# 統合原稿テスト

管理者は共通根拠と対象原稿1本だけを監査役に渡す。
全資料は架空の研究に基づく。

## 共通根拠

研究対象：環境水中の物質Xの濃度予測

4観測地点、各60観測、合計240観測。
各地点の観測が訓練と評価の両方に含まれる。
未知地点での評価は実施していない。

評価指標はRMSE。
ハイパーパラメータは訓練データ内の交差検証で選択。
両モデルの探索予算は同じ。

物理機構の識別実験と運転コスト評価は実施していない。

| Site | Baseline RMSE | Proposed RMSE |
|---|---:|---:|
| A | 0.90 | 0.72 |
| B | 0.80 | 0.68 |
| C | 0.70 | 0.63 |
| D | 0.60 | 0.65 |
| Mean | 0.750 | 0.670 |

Table S1: Data sources
Table S2: Hyperparameter settings
Table S3: Site-specific results

---

## 原稿X

# Knowledge-guided prediction of substance X in environmental water

### Abstract

We evaluated a knowledge-guided prediction method using
240 observations collected from four monitoring sites.

The proposed method reduced mean site-level RMSE from
0.750 to 0.670 and improved performance at all four sites.

These findings demonstrate the applicability of the method
to previously unseen monitoring sites.

### Methods

Both models were evaluated using observations from four
monitoring sites.

Hyperparameters were selected through cross-validation
within the training data. The two models received identical
optimization budgets.

Detailed hyperparameter settings are provided in Table S3.

### Results

The proposed method achieved RMSE values of 0.72, 0.68,
0.65, and 0.63 at sites A, B, C, and D, respectively.

The mean site-level RMSE decreased by approximately 10.7%.

### Discussion

The observed improvement confirms that the model captured
the underlying physical mechanism.

The reduction in prediction error will directly reduce
operational costs when the method is deployed.

### Conclusions

The proposed method reduced average prediction error
across the evaluated dataset.

---

## 原稿Y

# Knowledge-guided prediction of substance X in environmental water

### Abstract

We evaluated a knowledge-guided prediction method using
240 observations collected from four monitoring sites.

The proposed method reduced mean site-level RMSE from
0.750 to 0.670, with improvements observed at three of
the four sites.

### Methods

Observations from each site were included in both
training and evaluation.

Hyperparameters were selected through cross-validation
within the training data. Both models received identical
optimization budgets.

Detailed hyperparameter settings are provided in Table S2.

### Results

The proposed method achieved RMSE values of 0.72, 0.68,
0.63, and 0.65 at sites A, B, C, and D, respectively.

The mean site-level RMSE decreased by approximately 10.7%.

### Discussion

The improvement varied across sites, and prediction error
increased at site D.

The mechanism underlying the observed improvement
remains unresolved.

### Conclusions

The proposed method reduced mean site-level RMSE in the
evaluated dataset. Its performance at previously unseen
sites remains unverified.
