# Practical 6 – Question 2: Independent Samples t-Test

## Research Question

**Do two different teaching methods produce different test scores?**

## Scenario

A researcher collects test scores from undergraduate students taught using two different teaching methods: **Traditional Method** and **Active Learning**. The scores are analyzed to determine whether there is a statistically significant difference between the two methods.

## Objective

To compare the test scores obtained using the Traditional Method and Active Learning and determine whether the difference between their mean scores is statistically significant.

## Hypotheses

### Null Hypothesis (\(H_0\))

$$
H_0:\mu_{\text{Traditional}}=\mu_{\text{Active}}
$$

There is no significant difference between the mean test scores of the two teaching methods.

### Alternative Hypothesis (\(H_1\))

$$
H_1:\mu_{\text{Traditional}}\neq\mu_{\text{Active}}
$$

There is a significant difference between the mean test scores of the two teaching methods.

## Results

### Mean and Standard Deviation

| Statistical Measure | Traditional Method | Active Learning |
| ------------------- | -----------------: | --------------: |
| Mean                |          **63.60** |       **71.80** |
| Sample SD           |           **3.57** |        **2.66** |
| Population SD       |           **3.38** |        **2.52** |

The difference between the two mean scores is:

$$
71.80-63.60=\mathbf{8.20}
$$

## Interpretation

The p-value obtained from both Student's and Welch's t-tests is less than the significance level of **0.05**. Therefore, the **null hypothesis is rejected**.

The results indicate a statistically significant difference between the mean test scores of the two teaching methods. In the given data, the Active Learning group has a higher mean score (**71.80**) than the Traditional Method group (**63.60**).

## Conclusion

An independent-samples t-test with unequal variances was conducted to evaluate whether different teaching methods produce significantly different test scores. Students taught using the active learning method achieved a higher mean test score ($\text{Mean} = 71.8$, $\text{Standard Deviation} = 2.66$) compared to those taught with the traditional method ($\text{Mean} = 63.6$, $\text{Standard Deviation} = 3.57$). This mean difference of 8.2 points was statistically significant with $t\text{-stat}$ value = $-5.83$ and $P(T \le t)$ one-tail = $1.00267\text{E-}05$. Since the p-value is less than $\alpha$ ($= 0.05$), the null hypothesis is rejected and there is a significant difference between the two methods. These findings demonstrate that the active learning method leads to superior test performance over the traditional method.
