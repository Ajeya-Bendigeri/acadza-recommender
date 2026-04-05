Acadza Recommender System
Overview

This project is a student performance analyzer and recommendation engine. It helps students identify their weak subjects and topics and provides a personalized step-by-step learning plan (DOST plan) to improve their understanding and scores.

The system has two main parts:

Analyze — Look at a student’s past exam/test sessions and calculate:
Average score
Accuracy
Time per question
Weak and strong subjects
Recommend — Generate a personalized plan to help the student improve:
Suggest specific chapters to focus on
Provide questions from a question bank
Give reasoning and messages for each step
Include the type of DOST (learning activity) and parameters
How the System Works
___________________________________________________________________________________________

1. Analyzing Student Data

Each student has multiple sessions with data like:
Marks scored
Total questions
Chapters attempted
Time taken per question
I collected all sessions for a student and calculated:
avg_score = total marks / number of sessions
accuracy = total attempted questions / total questions
avg_time_per_question = total time / total attempted
I also created a chapter-wise breakdown per subject to see where the student struggles most.
Weak subjects are determined by lowest marks across sessions.

Note on messy data:

The marks field sometimes comes as a string or is missing.
I wrote a small utility function normalize_marks() to convert everything to a number safely.
If marks were missing, I assumed 0.
___________________________________________________________________________________________

2. Choosing DOSTs

DOSTs are different types of learning activities, e.g.:

practiceAssignment → Targeted practice questions
practiceTest → Full timed mock tests
concept → Theory explanation
revision → Multi-day structured review

My approach:

Identify weak subjects first.
Pick top 2 weak chapters per student based on past sessions.
For each weak subject, generate a practice assignment DOST.
Fill each step with:
Chapter names
Full question details (not just IDs)
Reason for the step (“Weak in Physics”)
Message for motivation (“Focus on these chapters…”)
Parameters from dost_config.json, like difficulty and number of questions
___________________________________________________________________________________________

3. Handling Question Selection

The question bank contains all questions for all subjects.
I built a function select_questions_full() which:
Filters questions by subject, chapter, and difficulty
Picks the top limit number of questions randomly
Returns full question details (question, solution, answer)
This ensures students get ready-to-use practice questions in the plan.
___________________________________________________________________________________________

4. Debugging Process

During development, I faced a few issues:

* Empty questions in recommendations
Bug: We were only storing IDs, not calling the full question selector.
Fix: Added select_questions_full() in generate_plan() and returned full question details.
* Attribute errors on sessions
Bug: The StudentSession object was treated like a dictionary.
Fix: Changed all accesses to proper attributes (s.subject, s.chapters) instead of s.get().
* Messy marks field
Some sessions had marks as a string, others missing
Used normalize_marks() to safely convert and avoid crashes.

My approach to debugging:

Read error traces carefully
Print intermediate values to see what was missing
Test small snippets in isolation
Tried different approaches, consulted AI suggestions for best practices

___________________________________________________________________________________________

5. Sample API Usage

    1. Analyze a student
    Method: POST URL: http://127.0.0.1:8000/analyze/STU_001

    2. Get personalized recommendations
    Method: POST URL: http://127.0.0.1:8000/recommend/STU_001

    3. Get a Question by ID
    Method: GET URL: http://127.0.0.1:8000/question/df3dbe4d58fed8a728e7eca0

    4. Get Leaderboard
    Method: GET URL: http://127.0.0.1:8000/leaderboard

    Swagger API: https://drive.google.com/file/d/1kxYp_21Hby1nitz4Bgfpn6-Bj620wFRm/view?usp=sharing
        
___________________________________________________________________________________________

6. Assumptions Made

Missing marks = 0
Difficulty defaults to "easy" if not specified in config
Weak chapters are top 2 chapters most frequently attempted in weak subjects
Random selection of questions from question bank

___________________________________________________________________________________________

7. What Could Be Improved

If I had more time:

Adaptive difficulty: Increase question difficulty based on student’s past performance
More DOST types: Mix concept explanations and formula revisions
Better insights: Show trends over time (graphs) for each subject
UI: Make a student dashboard instead of only APIs

___________________________________________________________________________________________

8. How I Approached the Build

Analyze student data first to see where they are strong and weak.
Identify weak subjects and chapters.
Map DOST types to each weakness.
Select questions from question bank with difficulty based on config.
Debug and validate to make sure outputs match expectations.
Iterate until API outputs match the required format for /analyze and /recommend.

___________________________________________________________________________________________


9. How to Run Locally


Step 1: Clone the Project

Open a terminal (or command prompt) and run:

git clone https://github.com/Ajeya-Bendigeri/acadza-recommender.git
cd acadza-recommender

Step 2: Create a Virtual Environment

python3 -m venv venv
source venv/bin/activate  # For Linux/Mac
venv\Scripts\activate     # For Windows

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Set Up Data

Make sure you have:

data/question_bank.json
data/student_performance.json
config/dost_config.json


Step 5: Run the API Server

Start the FastAPI server:

uvicorn app.main:app --reload

API will run at: http://127.0.0.1:8000/

Stpe 6: Test the APIs 
 Refer 5. Sample API Usage 

Step 7: Generate Sample Outputs for All Students

1. Create a folder structure for storing outputs:

    $ mkdir -p sample_outputs/analyze   
    $ mkdir -p sample_outputs/recommend

    *sample_outputs/analyze/ → for analysis results
    *sample_outputs/recommend/ → for recommendation plans

2. Run the script that generates outputs for all students:
    $ python generate_outputs.py

    * The script will automatically run /analyze and /recommend for each student.
    * JSON files for each student will be saved in the corresponding folders /analyze and /recommend. 

## Demo Video

I have recorded a short demo showing all the APIs working including `/analyze`, `/recommend`, `/question` and `/leaderboard` :

[Watch the demo video here] https://drive.google.com/file/d/1ThOdmhi6oPaZ6Z045VqshYlM3IiQKxI0/view?usp=sharing

In the video, you can see:
- Student performance analysis using `/analyze/{student_id}`
- Recommendation plan generation using `/recommend/{student_id}`
- Get a Question by ID using `/question/{question_id}`
- Get Leaderboard using `/leaderboard`
- Sample outputs being saved automatically in the `sample_outputs/` folder