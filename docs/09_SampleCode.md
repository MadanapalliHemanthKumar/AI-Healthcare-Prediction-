# SampleCode

CHAPTER 8  
SAMPLE CODE  
 
#======================== IMPORT PACKAGES 
===========================  
 
impor t numpy as np  
import matplotlib.pyplot as plt  
from tkinter.filedialog import askopenfilename  
import cv2  
from PIL import Image  
import matplotlib.image as mpimg  
import streamlit as st  
import base64  
st.markdown(f'<h1 style="color:#0000FF;text -align: center;f ont-
size:36px;">{"Federated -Reinforcement Learning -Assisted IoT Consumers 
System for Kidney Disease Images"}</h1>', unsafe_allow_html=True)  
def add_bg_from_local(image_file):  
    with open(image_file, "rb") as image_file:  
        encoded_string = base64.b6 4encode(image_file.read())  
    st.markdown(  
    f""" 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 45     <style>  
    .stApp {{  
        background -image: 
url(data:image/{"png"};base64,{encoded_string.decode()});  
        background -size: cover  
    }} 
    </style>  
    """, 
    unsafe_allow_html=True  
    ) 
add_bg_from_local('2.jpg')    
uploaded_file = st.file_uploader("Choose a file")  
# aa = st.button("UPLOAD IMAGE")  
if uploaded_file is None:  
    st.text("Please upload an image")  
else: 
    import numpy as np  
    img = mpimg.imread(uploaded_file)  
    st.text( uploaded_file)  
    st.image(img,caption="Original Image")  
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 46     #====================== READ A INPUT IMAGE 
=========================  
    # filename = askopenfilename()  
    # img = mpimg.imread(filename)  
    # plt.imshow(img)  
    # plt.title('Original Image' )  
    # plt.axis ('off')  
    # plt.show()  
    st.write(" ----------------------------------------------------------------------------------
")   
 
    #============================ PREPROCESS 
=================================  
        #==== RESIZE IMAGE ====  
    resized_image = cv2.resize(img,(300 ,300))  
    img_resize_orig = cv2.resize(img,((50, 50)))  
    fig = plt.figure()  
    plt.title('RESIZED IMAGE')  
    plt.imshow(resized_image)  
    plt.axis ('off')  
    plt.show()  
    st.image(resized_image,caption="Res ized Image")  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 47     st.write(" ----------------------------------------------------------------------------------
") 
 
    #==== GRAYSCALE IMAGE ====  
    SPV = np.shape(img)  
    try:             
        gray1 = cv2.cvtColor(img_resize_orig, cv2.COLOR_BGR2GRAY)  
    except:  
        gray1 = img_resize_orig    
    fig = plt.figure()  
    plt.title('GRAY SCALE IMAGE')  
    plt.imshow(gray1,cmap='gray')  
    plt.axis ('off')  
    plt.show()  
    st.image(gray1,caption="Gray Scale Image")  
 
    # ============== FEATURE EXTRAC TION ==============  
    st.write(" ----------------------------------------------------------------------------------
") 
    #=== MEAN STD DEVIATION ===  
    mean_val = np.mean(gray1)  
    median_val = np.median(gray1)  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 48     var_val = np.var(gray1)  
    features_ extraction = [mean_val,median_val,var_val]  
    print("====================================")  
    print("        Feature Extraction          ")  
    print("====================================")  
    print()  
    print(features_extraction)  
    st.write("====== ==============================")  
    st.write("        Feature Extraction          ")  
    st.write("====================================")  
    print()  
    st.write(features_extraction)  
 
    #=====================  5. IMAGE SPLITT ING 
======================== === 
    import os  
    import numpy as np  
    import cv2  
    from matplotlib import pyplot as plt  
    from sklearn.model_se lection import train_test_split   
    test_data1 = os.listdir('Kidney_stone/')  
    test_data2 = os.listdir('Normal/')  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 49     dot1= []  
    labels1 = []  
    for img11 in test_data1:  
            # print(img)  
            img_1 = mpimg.imread('Kidney_stone//' + "/" + img11)  
            img_1 = cv2.resize(img_1,((50, 50)))  
            try:             
                gray = cv2.cvtC olor(img_1, cv 2.COLOR_BGR2GRAY)  
            except:  
                gray = img_1      
            dot1.append(np.array(gray))  
            labels1.append(1)  
    for img11 in test_data2:  
            # print(img)  
            img_1 = mpimg.imread('Normal//' + "/" + img11)  
            img_1  = cv2.resize(img_1,((50, 50)))     
            try:             
                gray = cv2.cvtC olor(img_1, cv2.COLOR_BGR2GRAY)                
            except:  
                gray = img_1    
            dot1.append(np.array(gray))  
            labels1.append(2)    

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 50     x_train, x_test, y_train, y_test = train_test_split(dot1,labels1,test_size = 0.2, 
random_state = 101)  
        print()  
    print(" ------------------------------------- ") 
    print("       IMAGE SPLITTING               ")  
    print ("------------------------------------- ") 
    print()  
    print("Total no of data        :",len(dot1))  
    print("Total no of test data   :",len(x_train))  
    print("Total no of train data  :",len(x_test))  
        print()  
    st.write(" -------------------- ----------------- ") 
    st.write("       IMAGE SPLITTING               ")  
    st.write(" ------------------------------------- ") 
    print()  
     
    st.write("Total no of data        :",len(dot1))  
    st.write("Total no of train data   :",len(x_train))  
    st.write("Total no of test data  :",len(x_test))  
        # ===========  
        from keras.utils import to_categorical  
    import os  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 51     import argparse  
    from tensorflow.keras.models import Sequential  
    from sklearn.model_selection import train_test_ split 
    from tensorflow.keras.layers import Conv2D,MaxPooling2D,Flatten,Dense, 
Dropout  
        x_train1=np.zeros((len(x_train),50))  
    for i in range(0,len(x_train)):  
            x_train1[i,:]=np.mean(x_train[i])  
        x_test1=np.zeros((len(x_test),50 )) 
    for i in range(0,len(x_test)):  
            x_test1[i,:]=np.mean(x_test[i])  
    y_train1=np.array(y_train)  
    y_test1=np.array(y_test)  
     train_Y_one_hot = to_categorical(y_train1)  
    test_Y_one_hot = to_categorical(y_test)  
 
 
 
 
 
 
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 52
