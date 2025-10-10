# SystemRequirements

CHAPTER 5  
SYSTEM REQUIREMENTS  
5.1 HARDWARE REQUIREMENTS:  
 System                   :   Pentium IV 2.4 GHz  
 Hard Disk              :   200 GB  
 Mouse                   :   Logitech.  
 Keyboard         :   110 keys enhanced  
 Ram                   :   4GB  
5.2 SOFTWARE REQUIREMENTS:  
 O/S                      :  Windows  10. 
 Language           :  Python  
 Front End            : Streamlit  
 Software Used    : Anaconda Navigator – Spyder  IDE 
 
5.3 SOFTWARE DESCRIPTION:  
5.3.1 Python  
Python is one of t hose rare languages which can claim to be both simple  and 
powerful . You will find yourself pleasantly surprised to see how easy it is to 
concentrate on the solution to the problem rather than the syntax and structure of the 
language you are programming in.  The official introduction to Python is Python is an 
easy to learn, powerful programming language. It has efficient high -level data 
structures and a simple but effective approach to object -oriented programming. 
Python's elegant syntax and dynamic typing, t ogether with its interpreted nature, 
make it an ideal language for scripting and rapid application development in many 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 34 areas on most platforms. I will discuss most of these features in more detail in the 
next section.  
5.3.2 Features of Python  
 Simple  
Python  is a simple and minimalistic language. Reading a good Python 
program feels almost like reading English, although very strict English! This pseudo -
code nature of Python is one of its greatest strengths. It allows you to concentrate on 
the solution to the p roblem rather than the language itself.  
 Easy to Learn  
As you will see, Python is extremely easy to get started with. Python has an 
extraordinarily simple syntax, as already mentioned.  
 Free and Open Source  
Python is an example of a FLOSS  (Free/Libré and Ope n Source Software). In 
simple terms, you can freely distribute copies of this software, read its source code, 
make changes to it, and use pieces of it in new free programs. FLOSS is based on the 
concept of a community which shares knowledge. This is one of  the reasons why 
Python is so good - it has been created and is constantly improved by a community 
who just want to see a better Python.  
 High -level Language  
When you write programs in Python, you never need to bother about the low -
level details such as man aging the memory used by your program, etc.  
 Portable  
Due to its open -source nature, Python has been ported to (i.e. changed to make 
it work on) many platforms. All your Python programs can work on any of these 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 35 platforms without requiring any changes at all  if you are careful enough to avoid any 
system -dependent features.  
You can use Python on GNU/Linux, Windows, FreeBSD, Macintosh, Solaris, 
OS/2, Amiga, AROS, AS/400, BeOS, OS/390, z/OS, Palm OS, QNX, VMS, Psion, 
Acorn RISC OS, VxWorks, PlayStation, Sharp Za urus, Windows CE and PocketPC!  
You can even use a platform like Kivy  to create games for your computer and 
for iPhone, iPad, and Android.  
 Interpreted  
This requires a bit of explanation.  
A program written in a com piled language like C or C++ is converted from the 
source language i.e. C or C++ into a language that is spoken by your computer 
(binary code i.e. 0s and 1s) using a compiler with various flags and options. When 
you run the program, the linker/loader softw are copies the program from hard disk to 
memory and starts running it.  
Python, on the other hand, does not need compilation to binary. You just run 
the program directly from the source code. Internally, Python converts the source 
code into an intermediate form called bytecodes and then translates this into the 
native language of your computer and then runs it. All this, actually, makes using 
Python much easier since you don't have to worry about compiling the program, 
making sure that the proper libraries a re linked and loaded, etc. This also makes your 
Python programs much more portable, since you can just copy your Python program 
onto another computer and it just works!  
 Object Oriented  
Python supports procedure -oriented programming as well as object -orient ed 
programming. In procedure -oriented  languages, the program is built around 
procedures or functions which are nothing but reusable pieces of programs. In 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 36 object -oriented  languages, the program is built around objects which combine data 
and functionality. Python has a very powerful but simplistic way of doing OOP, 
especially when compared to big languages like C++ or Java.  
 Extensible  
If you need a critical piece of code to run very fast or want to have some piece 
of algorithm not to be open, you can code th at part of your program in C or C++ and 
then use it from your Python program.  
 Embeddable  
You can embed Python within your C/C++ programs to give scripting  
capabilities for your program's users.  
 Extensive Libraries  
The Python Standard Library is huge indeed . It can help you do various things 
involving regular expressions, documentation generation, unit testing, threading, 
databases, web browsers, CGI, FTP, email, XML, XML -RPC, HTML, WAV files, 
cryptography, GUI (graphical user interfaces), and other system -dependent stuff. 
Remember, all this is always available wherever Python is installed. This is called 
the Batteries Included  philosophy of Python.  
Besides the standard library, there are various other high -quality libraries 
which you can find at the Python P ackage Index . 
5.4 TESTING PRODUCTS:  
System testing is the stage of implementation, which aimed at ensuring that 
system works accurately and efficiently before the live  operation commence. 
Testing is the process of executing a program with the intent of finding an error. A 
good test case is one that has a high probability of finding an error. A successful 
test is one that answers a yet undiscovered error. 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 37  
Testing is vital to the success of the system.  System testing makes a logical 
assumption that if all parts of the system are correct, the goal will be successfully 
achieved. .  A series of tests are performed before the system is ready for the user 
acceptance testing.  Any engineered product can be tested in one of the following 
ways.  Knowing the specified function that a product has been designed to from, 
test can be conducted to demonstrate each function is fully operational.  Knowing 
the internal working of a product, tests can be conducted to ensure that “al gears 
mesh”, that is the internal operation of the product performs according to the 
specification and all internal components have been adequately exercised. 
 
5.4.1 UNIT TESTING: 
 
 
 
Unit testing is the testing of each module and the integration  of the 
overall system is done.  Unit testing becomes verification efforts on the smallest 
unit of software design in the module.  This is also known as ‘module testing’. 
The modules of the system are tested separately.  This testing is carried out during 
the programming itself.  In this testing step, each model is found to be working 
satisfactorily as regard to the expected output from the module.  There are some 
validation checks for the fields.  For example, the validation check is done for 
verifying the data given by the user where both format and validity of the data 
entered is included. It is very easy to find error and debug the system. 
 
5.4.2 INTEGRATION TESTING: 
 
 
Data can be lost across an interface, one module can have an adverse 
effect on the other sub function, when combined,  may not produce the desired 
major function.  Integrated testing is systematic testing that can be done with 
sample data.   The  need  for  the  integrated  test  is  to  find  the  overall system 
performance. There are two  types of integration testing. They are: 
i)      Top-down integration testing. 
ii)     Bottom-up integration testing. 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 38  
5.4.3 TESTING TECHN IQUES/STRATE GIES: 
 
 
 
 WHITE BOX TESTING: 
 
  
 
White Box testing is a test case design method that uses the control structure 
of the procedural design to drive cases.  Using the white box testing methods, we 
Derived  test cases that guarantee that all independent paths within a module have 
been exercised at least once. 
 
 
 BLACK BOX TESTING: 
 
 
 
1. Black box testing is done to find incorrect or missing function 
 
2. Interface error 
 
3. Errors in external database access 
 
4. Performance errors. 
 
5. Initialization and termination errors 
 
 
In ‘functional testing’, is performed to validate an application conforms to its 
specifications of correctly performs all its required functions. So this testing is 
also called ‘black box testing’.  It tests the external behaviour of the system.  Here 
the engine ered product can be tested knowing the specified function that a product 
has been designed to perform, tests can be conducted to demonstrate that each 
function is fully operational. 
 
 
5.4.4 SOFTWARE TESTING STRATE GIES 
 
 
VALIDATION TESTING: 
 
After the culmination of black box testing, software is completed assembly 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 39 as a package, interfacing errors have been uncovered and corrected and final 
series of software validation tests begin validation testing can be defined as many, 
But a single definition is that validation succeeds when the software functions in a 
manner that can be reasonably expected by the customer. 
 
 
 
USER ACCEPTANCE TESTING: 
 
 
 
 
User acceptance of the system  is the key factor for  the success  of the 
system.   The system  under  consideration  is tested  for user acceptance  by 
constantly keeping in touch with prospective system at the time of developing 
changes whenever required. 
 
 
OUTPUT TESTING: 
 
After performing the validation testing, the next step is output asking the 
user about the format required testing of the proposed system, since no system 
could be useful if it does not produce the required output in the specific format. 
The output displayed or generated by the system under consideration.  Here the 
output format is considered in two ways.  One is screen and the other is printed 
format.  The output format on the screen is found to be correct as the format was 
designed in the system phase according to the user needs.  For the hard copy also 
output comes out as the specified requirements by the user. Hence the output 
testing does not result in any connection in the system. 
5.5 TEST CASES:  
Test Case 1: Standard Input Validation  
Objective: Verify that the  system correctly processes a standard input image 
and performs accurate classification.  
Input: Image: Standard kidney stone image (e.g., from a well -documented 
dataset like Kaggle)  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 40 Preprocessing: Resize to standard dimensions, convert to grayscale  
Expecte d Output:  
 Feature Extraction: Accurate calculation of mean, median, variance  
 Model Generation: CNN 2D and SVM models trained correctly  
 Prediction: Accurate classification as "affected" or "not affected"  
 Result Generation: High accuracy and low error rate  
Test Case 2: Dataset Variability  
Objective: Assess the system's ability to handle images from different sources 
or datasets.  
Input: Image: Kidney stone image from a different dataset than the training 
dataset  
Preprocessing: Resize, convert to grayscale  
Expe cted Output:  
Feature Extraction: Consistent feature extraction results  
Model Generation: Models adapt well to new dataset characteristics  
Prediction: Accurate classification despite different dataset origin  
Result Generation: Maintains high accuracy and ac ceptable error rate  
Test Case 3: Image Quality Variation  
Objective: Evaluate system performance with images of varying quality (e.g., 
noise levels, blurriness).  
Input: Image: Low -quality image with noise or blurriness  
Preprocessing: Resize, convert to gray scale, apply noise reduction  
Expected Output:  
 Feature Extraction: Accurate despite noise  
 Model Generation: Models should handle low -quality images 
with proper preprocessing  
 Prediction: Correct classification despite image quality issues  
 Result Generation: Accuracy may be lower, but error rate should 
remain manageable  
Test Case 4: Edge Case - No Stone  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 41 Objective: Test system performance on images where no kidney stones are 
present.  
Input: Image: Medical image of a kidney without any stones  
Preprocessing: Resi ze, convert to grayscale  
Expected Output:  
Feature Extraction: Features extracted correctly, showing no presence of 
stones  
 Model Generation: SVM and CNN should classify correctly as 
"not affected"  
 Prediction: Accurate classification as "not affected"  
 Result  Generation: High accuracy and low error rate for images 
without stones  
Test Case 5: Performance with Mixed Stone Types  
Objective: Verify the system's capability to classify different types of kidney 
stones (e.g., calcified vs. non -calcified).  
Input: Image : Medical images showing different types of kidney stones  
Preprocessing: Resize, convert to grayscale  
Expected Output:  
Feature Extraction: Accurate extraction of features relevant to different stone 
types  
 Model Generation: Models should effectively differe ntiate 
between various stone types  
 Prediction: Correct classification of each stone type  
 Result Generation: High accuracy with detailed breakdown of 
error rates by stone type

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 42
