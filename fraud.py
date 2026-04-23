# ==========================================
# CREDIT CARD FRAUD DETECTION - FAST FINAL VERSION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.ensemble import RandomForestClassifier
from imblearn.over_sampling import SMOTE

# ==========================================
# STEP 1: LOAD DATA
# ==========================================
df = pd.read_csv("creditcard.csv")

print("\n=== First 5 Rows ===")
print(df.head())

# ==========================================
# STEP 2: CLASS DISTRIBUTION
# ==========================================
print("\n=== Original Class Distribution ===")
print(df['Class'].value_counts())

# ==========================================
# (OPTIONAL BUT IMPORTANT) SAMPLE DATA FOR SPEED
# ==========================================
df = df.sample(50000, random_state=42)

# ==========================================
# STEP 3: SPLIT DATA
# ==========================================
X = df.drop('Class', axis=1)
y = df['Class']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ==========================================
# STEP 4: BALANCE DATA (LIGHT SMOTE)
# ==========================================
smote = SMOTE(random_state=42, sampling_strategy=0.2)
X_resampled, y_resampled = smote.fit_resample(X_train, y_train)

print("\n=== After SMOTE ===")
print(pd.Series(y_resampled).value_counts())

# ==========================================
# STEP 5: TRAIN MODEL (FASTER RANDOM FOREST)
# ==========================================
model = RandomForestClassifier(
    n_estimators=30,
    random_state=42,
    n_jobs=-1
)

model.fit(X_resampled, y_resampled)

# ==========================================
# STEP 6: PREDICTION
# ==========================================
y_pred = model.predict(X_test)

# ==========================================
# STEP 7: EVALUATION
# ==========================================
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print("\n=== Accuracy ===")
print(accuracy)

print("\n=== Confusion Matrix ===")
print(cm)

print("\n=== Classification Report ===")
print(classification_report(y_test, y_pred))

# ==========================================
# STEP 8: COMBINED VISUALIZATION
# ==========================================
plt.figure(figsize=(12,5))

# Fraud vs Normal
plt.subplot(1, 2, 1)
sns.countplot(x='Class', data=df)
plt.title("Fraud vs Normal Transactions")

# Confusion Matrix
plt.subplot(1, 2, 2)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.tight_layout()
plt.show()