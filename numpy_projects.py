"""
Checkerboard Generator: Create a function that generates an matrix with a checkerboard pattern of 0s and 1s using slicing and indexing.

Test Score "Curving": Simulate a classroom scenario where you normalize a set of grades or apply a curve to all scores simultaneously using vectorization.

Basic Statistical Analyzer: Build a tool to load numerical data from a text file and calculate its mean, median, standard deviation, and variance.

Image-to-Grayscale Converter: Use NumPy's ability to handle multi-dimensional arrays to manipulate image pixel data (e.g., flipping images or converting color channels).

Climate Data Anomaly Detection: Analyze historical temperature datasets to identify outliers or "critical anomalies" that deviate significantly from the baseline mean.

Credit Card Fraud Detection: Predict fraudulent transactions by comparing new data points against recall and precision validation matrices. 

"""

#Checkerboard Generator: Create a function that generates an matrix with a checkerboard pattern of 0s and 1s using slicing and indexing.
import numpy as np

def create_checkerboard(i):
    #my definition
    """board = np.ones((input, input))
    borad[::2, ::2] = 0
    board[1::2, 1::2] = 0"""

    #best possible definition
    board = np.indices((i,i)).sum(axis = 0) % 2 #indices will create a 3d array of (2, i, i) and one matrix is row matrix another is column matrix with the row number
    return board

i = 5
result = create_checkerboard(i)
print(result)

#Test Score "Curving": Simulate a classroom scenario where you normalize a set of grades or apply a curve to all scores simultaneously using vectorization.

scores = np.array([67,88,65,78,96])
normalized_scores = (scores - scores.min()) / (scores.max() - scores.min())
standarized_scores = (scores - scores.mean()) / scores.std()

print(normalized_scores)
print(standarized_scores)

#Basic Statistical Analyzer: Build a tool to load numerical data from a text file and calculate its mean, median, standard deviation, and variance.

data = np.genfromtxt("numerical_data.txt")
data = data.astype("int64")
print(data)

mean = np.mean(data)
print(mean)

median = np.median(data)
print(median)

standard_deviation = data.std()
variance = data.var()

print(standard_deviation)
print(variance)

#Image-to-Grayscale Converter: Use NumPy's ability to handle multi-dimensional arrays to manipulate image pixel data (e.g., flipping images or converting color channels).
#Grayscale formula to convert coloured image to grayscale 
'''
Gray = 0.299R + 0.587G + 0.114B
'''
from PIL import Image
import matplotlib.pyplot as plt

image = Image.open("image.png")
img_arr = np.array(image)
print(img_arr)

gray = ((0.299 * img_arr[:,:,0]) + (0.587 * img_arr[:,:,1]) + (0.114 * img_arr[:,:,2]))

plt.imshow(gray, cmap = "gray")
plt.axis("off")
plt.show()


#Climate Data Anomaly Detection: Analyze historical temperature datasets to identify outliers or "critical anomalies" that deviate significantly from the baseline mean.

climate_data = np.genfromtxt("climate_data.txt")
arr = np.array(climate_data)
arr = arr.astype("int64")
print(arr)

mean_temp = arr.mean()
std_temp = arr.std()

outliers = arr[np.abs(arr - mean_temp) > 2 * std_temp]

print("Mean Temp: ", mean_temp)
print("Standard Deviation: ", std_temp)
print("Outliers: ", outliers)

#Credit Card Fraud Detection: Predict fraudulent transactions by comparing new data points against recall and precision validation matrices. 

# 0 = normal transaction
# 1 = fraudulent transaction

actual = np.array([
    0, 0, 1, 0, 1,
    0, 1, 0, 0, 1
])

predicted = np.array([
    0, 1, 1, 0, 1,
    0, 0, 0, 0, 1
])


'''
there are 4 possibilites
1. True Positive (TP): model says fraud and actually fraud
2. True Negative (TN): Model says normal and actually normal
3. False Positive (FP): Model says fraud but actually normal
4. False Negative (FN): Model says normal but acutally fraud
'''

# calculate confusion matrix values
TP = np.sum((actual == 1) & (predicted == 1))
TN = np.sum((actual == 0) & (predicted == 0))
FP = np.sum((actual == 0) & (predicted == 1))
FN = np.sum((actual == 1) & (predicted == 0))

print(TP)
print(TN)
print(FP)
print(FN)

precision = TP/(TP + FP)
print("Precision: ", precision)

recall = TP/(TP+FN)
print("Recall: ", recall)
