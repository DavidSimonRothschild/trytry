# Statistical Analysis Examples in R

# Set seed for reproducibility
set.seed(42)

# ============================================================
# 1. DESCRIPTIVE STATISTICS
# ============================================================
cat("=" , rep("=", 58), "\n", sep="")
cat("DESCRIPTIVE STATISTICS\n")
cat("=" , rep("=", 58), "\n\n", sep="")

# Generate sample data
n <- 200
data <- data.frame(
  group = sample(c("A", "B", "C"), n, replace = TRUE),
  value1 = rnorm(n, mean = 50, sd = 10),
  value2 = rnorm(n, mean = 100, sd = 25),
  value3 = rpois(n, lambda = 5)
)

cat("Summary Statistics:\n")
print(summary(data))

cat("\nGroup-wise Statistics:\n")
aggregate(value1 ~ group, data = data, FUN = function(x) {
  c(mean = mean(x), sd = sd(x), median = median(x))
})

# ============================================================
# 2. HYPOTHESIS TESTING
# ============================================================
cat("\n", "=" , rep("=", 58), "\n", sep="")
cat("HYPOTHESIS TESTING\n")
cat("=" , rep("=", 58), "\n\n", sep="")

# T-Test: Compare two groups
group_a <- data$value1[data$group == "A"]
group_b <- data$value1[data$group == "B"]

cat("--- Two-Sample T-Test (Group A vs B) ---\n")
t_result <- t.test(group_a, group_b)
cat("t-statistic:", round(t_result$statistic, 4), "\n")
cat("p-value:", round(t_result$p.value, 4), "\n")
cat("95% CI:", round(t_result$conf.int, 4), "\n")

# ANOVA: Compare all groups
cat("\n--- One-Way ANOVA ---\n")
anova_result <- aov(value1 ~ group, data = data)
print(summary(anova_result))

# Chi-Square Test
cat("\n--- Chi-Square Test ---\n")
contingency_table <- table(
  data$group, 
  cut(data$value1, breaks = c(-Inf, 45, 55, Inf), labels = c("Low", "Medium", "High"))
)
print(contingency_table)
chi_result <- chisq.test(contingency_table)
cat("\nChi-square:", round(chi_result$statistic, 4), "\n")
cat("p-value:", round(chi_result$p.value, 4), "\n")

# ============================================================
# 3. CORRELATION ANALYSIS
# ============================================================
cat("\n", "=" , rep("=", 58), "\n", sep="")
cat("CORRELATION ANALYSIS\n")
cat("=" , rep("=", 58), "\n\n", sep="")

# Correlation matrix
numeric_data <- data[, c("value1", "value2", "value3")]
cor_matrix <- cor(numeric_data)
cat("Correlation Matrix:\n")
print(round(cor_matrix, 4))

# Correlation test
cat("\n--- Pearson Correlation Test (value1 vs value2) ---\n")
cor_test <- cor.test(data$value1, data$value2)
cat("Correlation:", round(cor_test$estimate, 4), "\n")
cat("p-value:", round(cor_test$p.value, 4), "\n")

# ============================================================
# 4. LINEAR REGRESSION
# ============================================================
cat("\n", "=" , rep("=", 58), "\n", sep="")
cat("LINEAR REGRESSION\n")
cat("=" , rep("=", 58), "\n\n", sep="")

# Simple linear regression
model_simple <- lm(value2 ~ value1, data = data)
cat("--- Simple Linear Regression ---\n")
print(summary(model_simple))

# Multiple linear regression
model_multi <- lm(value2 ~ value1 + value3 + group, data = data)
cat("\n--- Multiple Linear Regression ---\n")
print(summary(model_multi))

# Model diagnostics
cat("\n--- Model Diagnostics ---\n")
cat("R-squared:", round(summary(model_multi)$r.squared, 4), "\n")
cat("Adjusted R-squared:", round(summary(model_multi)$adj.r.squared, 4), "\n")
cat("F-statistic:", round(summary(model_multi)$fstatistic[1], 4), "\n")

# ============================================================
# 5. NON-PARAMETRIC TESTS
# ============================================================
cat("\n", "=" , rep("=", 58), "\n", sep="")
cat("NON-PARAMETRIC TESTS\n")
cat("=" , rep("=", 58), "\n\n", sep="")

# Wilcoxon test
cat("--- Wilcoxon Rank Sum Test ---\n")
wilcox_result <- wilcox.test(group_a, group_b)
cat("W-statistic:", wilcox_result$statistic, "\n")
cat("p-value:", round(wilcox_result$p.value, 4), "\n")

# Kruskal-Wallis test
cat("\n--- Kruskal-Wallis Test ---\n")
kruskal_result <- kruskal.test(value1 ~ group, data = data)
cat("Chi-squared:", round(kruskal_result$statistic, 4), "\n")
cat("p-value:", round(kruskal_result$p.value, 4), "\n")

cat("\n", "=" , rep("=", 58), "\n", sep="")
cat("ANALYSIS COMPLETE\n")
cat("=" , rep("=", 58), "\n", sep="")
