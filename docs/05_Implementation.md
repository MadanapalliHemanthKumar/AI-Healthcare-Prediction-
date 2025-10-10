# Implementation

CHAPTER 4  
IMPLEMENTATION  
 
4.1 MODULES:  
 Input and Preliminary process  
 Feature Extraction  
 Model Generation  
 Prediction  
 Resul t Generation  
 Assistant  
4.2 MODULES DESCRIPTION:  
4.2.1:  INPUT AND PRELIMINARY PROCESS : 
 The dataset, Kidney stone image dataset  is implemented as input. The dataset 
is taken from dataset repository. The input dataset is in the format ‘.png, ‘.jpg.  
 Dataset Li nk: (https://www.kaggle.com/datasets/nazmul0087/ct -kidney -
dataset -normal -cyst-tumor -and-stone ) 
 In this step, we have to read or load the input image by  using the imread () 
function.  
 The input image is used to detect or classify the affected or not . 
 In our process, we are used the tkinter file dialogue box for selecting the input 
image.  
 Kidney stone images are sourced from Kaggle or similar repositories t o ensure 
a diverse dataset encompassing various types and stages of kidney stones. This 
step ensures that the dataset is representative and suitable for training and 
evaluation of the models.  
 In our process, we have to resize the image and convert the imag e into gray 
scale.  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 29  To resize an image , you  call the resize () method on  it, passing in a two -
integer tuple argument representing the width and height of the resized image.  
 The function doesn't modify the used image; it instead returns another Image 
with t he new dimensions.  
 Convert an Image to Grayscale  in Python Using the Conversion Formula and 
the matplotlib Library.  
 We can also convert an image to grayscale using the standard RGB to 
grayscale conversion formula that is  imgGray = 0.2989 * R + 0.5870 * G + 
0.1140 * B.  
4.2.2 : FEATURE EXTRACTION:  
 Mean, median, and variance are also commonly used in image processing to 
characterize the statistical properties of pixel values within an image. Here's 
how they are applied:  
 Mean : In image processing, the mean can be calculated across pixel values 
within a region of interest (ROI) or the entire image. It represents the average 
intensity level of the pixels and is often used for image normalization, contrast 
adjustment, and filtering operations. Mean filtering, for e xample, replaces each 
pixel value with the average of its neighborhood, which can help reduce noise 
and smooth the image.  
 Median : The median is particularly useful for noise reduction in images. 
Median filtering replaces each pixel value with the median va lue of its 
neighborhood. This operation is effective at preserving edges and fine details 
while reducing the impact of salt -and-pepper noise or other impulse noise 
types.  
 Variance : Variance measures the variability or contrast in pixel values within 
an ima ge. High variance indicates a wide range of pixel intensities, while low 
variance suggests a more uniform distribution of intensities. Variance is often 
used in texture analysis, where it can help distinguish between regions of 
uniform texture and regions with varying textures.  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 30 4.2.3 : IMAGE SPLLITING:  
 During the machine learning process, data are needed so that learning can take 
place.  
 In addition to the data required for training, test data are needed to evaluate the 
performance of the algorithm in order to see how well it works.  
 In our process, we considered 70% of the input dataset to be the training data 
and the remaining 30% to be the testing data.  
 Data splitting is the act of pa rtitioning available data into two portions, usually 
for cross -validator  purposes.   
 One Portion  of the data is used  to develop a predictive model and the other to 
evaluate the model's performance.  
 Separating data into training and testing sets is an important part of evaluating 
data mining models.  
 Typically, when you separate  a data set into a training set and testing set, most 
of the data is used for training, and a smaller portion of the data is used for 
testing.  
4.2.4 : CLASSIFICATION:  
 In machine learning, classification refers  to a predictive modelling problem 
where a clas s label is predicted for a given example of input data .  
 Classification is  the task of predicting a discrete class label . Regression is the 
task of predicting a continuous quantity.  
 In machine learning, classification is a supervised learning concept which  
basically  categorizes a set of data into classes . 
 Before classification, we should have split the data into test and train.  
 Most of data’s are used for training and smaller portion of the data’s are used 
for testing.  
 Training data is used for evaluate the  model and testing data is used for 
predictive the model.  
 After data splitting, we have to implement the classification algorithm.  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 31  In our process, we have to implement the deep  learning algorithm such as and 
CNN  and SVM effectively.  
 A convolutional neural  network  (CNN or ConvNet) is a network 
architecture for deep learning that learns directly from data. CNNs are 
particularly useful for finding patterns in images to recognize objects, classes, 
and categories. They can also be quite effective for classifyin g audio, time -
series, and signal data.  
 
 Support Vector Machines (SVM):  SVM is employed for its ability to 
classify data by finding the optimal hyperplane that maximizes the margin 
between different classes.  
  SVMs are trained using the extracted features t o learn the decision boundary 
between kidney stone and normal kidney images.  
4.2.5 : PREDICTION:  
 The trained models are used for prediction to determine whether a given 
medical image depicts a kidney stone or not. This prediction capability 
supports clinica l decision -making by providing automated diagnostic 
assistance based on image analysis.  
 
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 32 4.2.6 : RESULT GENERATION:  
The Final Result will get generated based on the overall classification and prediction. 
The performance of this proposed approach is evaluat ed using some measures like,  
 Accuracy  
Accuracy of classifier refers to the ability of classifier. It predicts the class label 
correctly and the accuracy of the predictor refers to how well a given predictor can 
guess the value of predicted attribute for a new data.  
AC= (TP+TN)/ (TP+TN+FP+FN)  
TP – True Positive                                           TN – True Negative  
FP – False Positive                                             FN – False Positive  
 Error Rate:  Error rate, also known as classification err or or misclassification 
rate, measures the frequency of incorrect predictions made by an algorithm 
compared to the ground truth.  
4.2.7 : ASSISTANT:  
 To enhance usability and accessibility, a chatbot interface is integrated into the 
system.  
 The chatbot inte racts with users, providing intuitive feedback on diagnostic 
results generated by SVM and CNN -2D models.  
 This interface improves user interaction by offering explanations and insights 
into classification outcomes, thereby facilitating informed decision -making in 
clinical settings.  
 
 
 
 
 
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 33
