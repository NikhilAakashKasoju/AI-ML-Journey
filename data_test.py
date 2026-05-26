import numpy as np
import pandas as pd

arr2 = np.random.randint(40,101, size = (5,3))
print(arr2)

mean_score = np.mean(arr2[0])
print(mean_score)

df = pd.DataFrame(arr2, columns=["Math", "Science", "English"])
df["Total"] = df["Math"] + df["Science"] + df["English"]

print(df)

filtered_df = df[df["Math"]>70]