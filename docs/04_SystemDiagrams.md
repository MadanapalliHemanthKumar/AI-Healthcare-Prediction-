# SystemDiagrams

CHAPTER 3  
SYSTEM DIAGRAMS  
 
 
List of Symbols  
 
 
 
 
 
 
 
 SYMBOL SYMBOL NAME  
    
  
Use Case  
  
Actor 
  
Control flow 
  
Decision Start 
  
Start Node  
  
End State  
  
Action state  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 14 3.1 SYSTEM ARCHITECTURE:  
 
FIGURE 3.1: SYSTEM ARCHITECTURE  
 
The architecture diagram begins with Input and Data Preprocessing, where the kidney stone images 
are collected, resized, and normalized to ensure consistency and quality. In the Feature Extraction 
stage, statistical measures such as mean, median, and variance are calculated from the pre-
processed  images to capture relevant information. This is followed by Model Training, where 
Convolutional Neural Networks (CNNs) and Support Vector Machines (SVMs) are developed and 
trained using the extracted features to classify images. Finally, in the Prediction and Evaluation 
phase, the trained models are use d to make predictions on new data, and their performance is 
assessed by measuring accuracy and error rates to gauge effectiveness.  
3.2 FLOW DIAGRAM  
A flow diagram is a graphical representation of a process or system that illustrates 
the sequence of steps o r actions involved. It is used to visually map out the flow of 
tasks, decisions, and information, helping to understand and analyze complex 
processes.  
Here are key aspects of a flow diagram:  
Process Representation: It shows the flow of activities or steps in a process, typically 
using standardized symbols like rectangles for processes, diamonds for decisions, 
and arrows for flow direction.  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 15 Sequential Steps: It highlights the order in which tasks or actions are performed, 
providing a clear, step -by-step view  of how a process progresses.  
Decision Points: Flow diagrams often include decision points where different paths 
or outcomes may occur based on specific conditions, helping to capture the 
complexity of decision -making within the process.  
Information Flow: It illustrates how information or materials move between different 
stages or components, providing insights into the interaction between different 
elements of the system.  
 
 
 
FIGURE 3.2: FLOW DIAGRAM  
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 16 The process begins with loading and resizing the kidney  stone dataset images for uniformity. 
Statistical features like mean, median, and variance are then extracted from these images. A 
Convolutional Neural Network (CNN) and a Support Vector Machine (SVM) are trained to classify 
the images as affected or not. Finally, predictions are made, and the models' performance is 
evaluated based on accuracy and error rates.  
 
3.3 DATA FLOW DIAGRAM : 
Level 0:  
 
FIGURE 3.3.3: DFD – 0 
 
In the Level 0 Data Flow Diagram (DFD) for the kidney stone analysis system, the process st arts 
with the Kidney Stone Dataset as input, which consists of images. These images undergo Image 
Resize to standardize them. The resized images are then forwarded to subsequent stages, such as 
feature extraction and model training. This high -level diagram  provides an overview of data flow 
from input through initial processing to further analysis.  
Level 1:  
 
 
FIGURE 3.3.3: DFD – 1 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 17  
In the Level 1 Data Flow Diagram (DFD) for the kidney stone analysis system, the process begins 
with the Kidney Stone Dataset c ontaining the images to be analysed. Initially, these images 
undergo Image Resize to standardize their dimensions. Following this, the resized images are 
subjected to Image Slicing, where they are divided into two subsets: the Training Set and the Test 
Set. The Training Set is used for training the model, while the Test Set is reserved for evaluating its 
performance. This Level 1 DFD elaborates on the detailed steps from resizing the images to 
preparing them for training and testing, outlining the flow of d ata through these processes.  
 
Level 2:  
 
 
FIGURE 3.3.3: DFD - 2 
 
In the Level 2 Data Flow Diagram (DFD) for the kidney stone analysis system, the process begins 
with the Kidney Stone Dataset, which is resized to ensure consistency in image dimensions. The 
resized images are then split into a Training Set and a Test Set. The Training Set is used for Feature 
Extraction, where statistical features are computed, and Model Training, where Convolutional 
Neural Networks (CNNs) and Support Vector Machines (SVMs) ar e trained using these features. 
Meanwhile, the Test Set is used for Prediction, where the trained models classify the images, and 
the results are evaluated for accuracy and error rates. This diagram provides a detailed view of the 
image processing pipeline , from resizing and splitting to training and prediction.  
 
 
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 18 3.4 UML DIAGRAMS:  
UML stands for Unified Modelling Language. UML is a standardized general -
purpose modelling language in the field of object -oriented software engineering. The 
standard is managed , and was created by, the Object Management Group.  
The goal is for UML to become a common language for creating models of object 
oriented computer software. In its current form UML is comprised of two major 
components: a Meta -model and a notation. In the future, some form of method or 
process may also be added to; or associated with, UML.  
The Unified Modelling Language is a standard language for specifying, 
Visualization, Constructing and documenting the artifacts of software system, as well 
as for busine ss modelling and other non -software systems.  
The UML represents a collection of best engineering practices that have proven 
successful in the modelling of large and complex systems. The UML is a very 
important part of developing objects oriented software and the software development 
process. The UML uses mostly graphical notations to express the design of software 
projects.  
3.4.1 USE CASE DIAGRAM:  
Use-case diagrams describe the high -level functions and scope of a system. These 
diagrams also identify the in teractions between the system and its actors. The use 
cases and actors in use -case diagrams describe what the system does and how the 
actors use it, but not how the system operates internally.  
A use case is  a list of actions or event steps typically defini ng the interactions 
between a role (known in the Unified Modelling Language (UML) as an actor) and a 
system to achieve a goal . The actor can be a human or other external system.  
UML use case diagrams are ideal for:  
 Representing the goals of system -user int eractions  
 Defining and organizing functional requirements in a system  
 Specifying the context and requirements of a system  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 19  Modelling the basic flow of events in a use case  
Notations:   
 Use cases : Horizontally shaped ovals that represent the different uses th at a user 
might have.  
 Actors : Stick figures that represent the people actually employing the use cases.  
 Associations : A line between actors and use cases. In complex diagrams, it is 
important to know which actors are associated with which use cases.  
 System  boundary boxes : A box that sets a system scope to use cases. All use 
cases outside the box would be considered outside the scope of that system. For 
example, Psycho Killer is outside the scope of occupations in the chainsaw 
example found below.  
 Packages : A UML shape that allows you to put different elements into groups. 
Just as with component diagrams, these groupings are represented as file folders.  
 
FIGURE  3.4.1: USE CASE  DIAGRAM  
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 20 The use case diagram illustrates interactions between Users and the Syste m. Users upload images, 
which are processed through Feature Extraction and Model Training. They then receive Prediction 
Results. System Administrators manage the database and system configurations. The diagram 
shows how these interactions support the overa ll kidney stone analysis process.  
 
3.4.2 ACTIVITY  DIAGRAM : 
This shows the flow of events within the system. The activities that occur within a 
use case or within an objects behaviour typically occur in a sequence. An activity 
diagram is designed to be simp lified look at what happens during an operations or a 
process. Each activity is represented by a rounded rectangle the processing within an 
activity goes to compilation and then an automatic transmission to the next activity 
occurs. An arrow represents the  transition from one activity to the next. An activity 
diagram describes a system in terms of activities. Activities are the state that 
represents the execution of a set of operations.  
These are similar to flow chart diagram and dataflow.  
Initial state : which state is starting the process?  
Action State : An action state represents the execution of an atomic action, typically 
the invocation of an operation. An action state is a simple state with an entry action 
whose only exit transition is triggered by the  implicit event of completing the 
execution of the entry action.  
Transition : A transition is a directed relationship between a source state vertex and a 
target state vertex. It may be part of a compound transition, which takes the static 
machine from one s tatic configuration to another, representing the complete response 
of the static machine to a particular event instance.  
Final state:  A final state represents the last or "final" state of the enclosing 
composite state. There may be more than one final stat e at any level signifying that 
the composite state can end in different ways or conditions.  
When a final state is reached and there are no other enclosing states it means that the 
entire state machine has completed its transitions and no more transitions can occur.  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 21 Decision : A state diagram (and by derivation an activity diagram) expresses decision 
when guard conditions are used to indicate different possible transitions that depend 
on Boolean conditions of the owning object.  
 
 
 
FIGURE  3.4.2: ACTIVITY  DIAGRAM  
 
 
The activity diagram outlines the workflow for analyzing kidney stone images. It starts with Image 
Acquisition, where images are collected and prepared. Data Preprocessing follows, resizing and 
normalizing the images. In the Feature Extraction stage , statistical features are computed. The 
Model Training phase then trains CNNs and SVMs with these features. Prediction uses the trained 
models to classify new images, and Results Evaluation assesses the predictions, calculating 
accuracy and error rates fo r feedback.  
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 22  
3.4.3 SEQUENCE  DIAGRAM : 
Sequence diagrams document the interactions between classes to achieve a result, 
such as a use case. Because UML is designed for object -oriented programming, these 
communications between classes are known as messages. The Sequence diagram 
lists objects horizontally, and time vertically, and models these messages over time.  
Graphical Notation : In a Sequence diagram, classes and actors are listed as 
columns, with vertical lifelines indicating the lifetime of the object ov er time.  
Actors: An actor in a UML diagram represents a type of role where it interacts  with 
the system and its objects. It is important to note here that an actor is always outside 
the scope of the system we aim to model using the UML diagram.  
Lifelines : A lifeline is a named element which depicts an individual participant in a 
sequence diagram. So basically each instance in a sequence diagram is represented 
by a lifeline. Lifeline elements are located at the top in a sequence diagram.  
Messages: Communicat ion between objects is depicted using messages. The 
messages appear in a sequential order on the lifeline.  We represent messages using 
arrows.  Lifelines and messages form the core of a sequence diagram.  
Self-Message: Certain scenarios might arise where the  object needs to send a 
message to itself. Such messages are called Self Messages and are represented with a 
U shaped arrow.  
Reply Message: Reply messages are used to show the message being sent from the 
receiver to the sender. We represent a return/reply message using an open arrow head 
with a dotted line. The interaction moves forward only when a reply message is sent 
by the receiver  
 
 
 
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 23  
FIGURE 3.4.3: SEQUENCE DIAGRAM  
 
In the sequence diagram, the flow of interactions begins with the User initiating the  process by 
providing kidney stone images for analysis. The System then performs Data Preprocessing, which 
includes resizing and normalizing the images. Once the images are preprocessed, the Feature 
Extraction step calculates statistical features like mean , median, and variance. These features are 
then fed into the Model Training phase, where both Convolutional Neural Networks (CNNs) and 
Support Vector Machines (SVMs) are trained. After training, the Prediction phase uses these 
models to classify new images . Finally, the System generates Results including accuracy and error 
rates, which are presented to the User for review.  
 
3.4.4 ER DIAGRAM:  
An Entity Relationship (ER) Diagram is a type of flowchart that illustrates how 
“entities” such as people, objects or  concepts relate to each other within a system.  
ER Diagrams are most often used to design or debug relational databases in the fields 
of software engineering, business information systems, education and research.  
Also known as ERDs or ER Models, they use  a defined set of symbols such as 
rectangles, diamonds, ovals and connecting lines to depict the interconnectedness of 
entities, relationships and their attributes.  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 24 They mirror grammatical structure, with entities as nouns and relationships as verbs.  
Nota tion:  
Entity   
A definable thing —such as a person, object, concept or event —that can have data 
stored about it. Think of entities as nouns. Examples: a customer, student, car or 
product. Typically shown as a rectangle.  
Entity type:  A group of definable thin gs, such as students or athletes, whereas the 
entity would be the specific student or athlete. Other examples: customers, cars or 
products.  
Entity set:  Same as an entity type, but defined at a particular point in time, such as 
students enrolled in a class on the first day.  
Other examples: Customers who purchased last month, cars currently registered in 
Florida. A related term is instance, in which the specific person or car would be an 
instance of the entity set.  
Entity categories:  Entities are categorized  as strong, weak or associative. A  strong 
entity  can be defined solely by its own attributes, while a  weak entity  cannot. An 
associative entity associates entities (or elements) within an entity set.   
Entity keys:  Refers to an attribute that uniquely defin es an entity in an entity set. 
Entity keys can be super, candidate or primary.  Super key:  A set of attributes (one 
or more) that together define an entity in an entity set.   
Candidate key:  A minimal super key, meaning it has the least possible number of 
attributes to still be a super key. An entity set may have more than one candidate 
key. Primary key:  A candidate key chosen by the database designer to uniquely 
identify the entity set.  Foreign key:  Identifies the relationship between entities.  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 25 Relationship   
How entities act upon each other or are associated with each other. Think of 
relationships as verbs.  
For example, the named student might register for a course.  
The two entities would be the student and the course, and the relationship depicted is 
the a ct of enrolling, connecting the two entities in that way.  
Relationships are typically shown as diamonds or labels directly on the connecting 
lines.  
 
 
 
FIGURE  3.4.4: ER DIAGRAM  
 
The Entity -Relationship (ER) diagram outlines the database structure for kidn ey stone analysis. It 
includes key entities such as Image (with attributes like image ID and file path), Feature (storing 
statistical data like mean and variance), Model (detailing trained models with IDs and parameters), 
and Prediction (recording classifi cation results). The diagram shows how each Image links to 
multiple Features, each Model generates multiple Predictions, and each Prediction connects to a 
specific Image and Model, ensuring efficient data management and querying.  
 
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 26 3.4.5 CLASS DIAGRAM:  
Class diagrams identify the class structure of a system, including the properties and 
methods of each class. Also depicted are the various relationships that can exist 
between classes, such as an inheritance relationship.  
Part of the popularity of Class diag rams stems from the fact that many CASE tools, 
such as Rational XDE, will auto -generate code in a variety of languages, these tools 
can synchronize models and code, reducing the workload, and can also generate 
Class diagrams from object -oriented code.  
Graphical Notation:  The elements on a Class diagram are classes and the 
relationships between them.  
Class : Classes are building blocks in object -oriented programming. A class is 
depicted using a rectangle divided into three section.  
The top section is name o f class; the middle section defines the properties of class. 
The bottom section list the methods of the class.  
Association:  An Association is a generic relationship between two classes, and is 
modelled by a line connecting the two classes.  
This line can b e qualified with the type of relationship, and can also feature 
multiplicity rule (e.g. one -to-one, one -to-many, many -to-many) for the relationship.  

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 27  
 
FIGURE  3.4.5: CLASS DIAGRAM  
 
 
The class diagram outlines the system's structure, featuring classes like Image (with attributes such 
as ID and file path), Feature (containing statistical data), Model (detailing CNN and SVM 
configurations), and Prediction (recording classification results). It shows relationships where 
Image links to multiple Features, Model g enerates multiple Predictions, and Prediction connects to 
both Image and Model, facilitating data management and interaction.  
 
 
 
 
 
 
 
 
 

AI health disease prediction  using X -rays image recognition                            23MCAA26  
Kristu Jayanti College                                                                                                        pg. 28
