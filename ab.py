from statsmodels.stats.proportion import proportions_ztest,confint_proportions_2indep

# A组：1000人，100人购买
# B组：1000人，120人购买

count = [100, 120]
nobs = [1000, 1000]

z_stat, p_value = proportions_ztest(
    count,
    nobs,
    alternative='two-sided'
)

print("Z值：", z_stat)
print("双侧p-value：", p_value)

count_a = 100
nobs_a = 1000

count_b = 120
nobs_b = 1000

lower, upper = confint_proportions_2indep(
    count_b, nobs_b,
    count_a, nobs_a,
    method="wald"
)

print("95%置信区间下限：", lower)
print("95%置信区间上限：", upper)


from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

# 两组预期转化率
p_a = 0.10
p_b = 0.12

# 计算效应量
effect_size = proportion_effectsize(p_a, p_b)

# 创建样本量计算工具
analysis = NormalIndPower()

# 计算每组所需样本量
sample_size = analysis.solve_power(
    effect_size=effect_size,
    power=0.8,
    alpha=0.05,
    ratio=1,
    alternative="two-sided"
)

print("每组所需样本量：", sample_size)
print("每组实际需要人数：", int(sample_size) + 1)
